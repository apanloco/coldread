#!/usr/bin/env python3
"""The coldread gate: text is published only after a cold read of exactly that text.

  coldread.py hook                    Claude Code PreToolUse hook for Bash; reads the hook's JSON on stdin and
                                      blocks a command that would publish text without a stamp
  coldread.py stamp -- <command>      records the text <command> would publish as read
  coldread.py texts -- <command>      prints the text <command> would publish
  coldread.py comments <repo> <range> prints the code comments the commits in <range> (such as origin/main..fix/x)
                                      add, as path:line: text

Coldread is for pull requests: their title and description, their commit messages and the comments they add to
the code. Publishing means: gh pr create|edit|merge with a title or body, gh api on a pulls endpoint with a title
or body field, and git push from a repo whose origin matches a line of ~/.config/coldread/repos (a glob such as
github.com/jellyfin/*): the messages of the commits it sends that no remote-tracking branch holds yet. Local
commits are not gated, so nothing is polished before it is published. Code comments are not gated here: the
skill reads them from the branch before the pull request is opened.

The stamp is the SHA-256 of the text, so a stamped text passes whatever command carries it, and any change to the
text needs a new read.
"""
import fnmatch
import hashlib
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys
import time

HOME = pathlib.Path.home()
STAMPS = HOME / ".cache/coldread/passed"
REPOS = HOME / ".config/coldread/repos"
OPERATORS = {"&&", "||", ";", "|", "&", "(", ")", ";;"}
GH_VERBS = {"create", "edit", "merge"}


class Unreadable(Exception):
    """The command publishes text the gate cannot read from the command line."""


def literal(value):
    if "$" in value or "`" in value:
        raise Unreadable(f"{value[:40]!r} is expanded by the shell; give the text or file path literally")
    return value


def read_file(path, cwd):
    if path == "-":
        raise Unreadable("text from stdin; use a file")
    p = pathlib.Path(os.path.expanduser(literal(path)))
    p = p if p.is_absolute() else pathlib.Path(cwd) / p
    try:
        return p.read_text()
    except OSError as e:
        raise Unreadable(f"cannot read {p}: {e.strerror}")


def canonical(parts):
    return "\n\n".join(p.strip() for p in parts if p and p.strip())


def option(args, i, longs, shorts):
    """The value of the option at args[i] if it is one of longs/shorts, with how many tokens it used."""
    a = args[i]
    for name in longs:
        if a == name and i + 1 < len(args):
            return args[i + 1], 2
        if a.startswith(name + "="):
            return a[len(name) + 1:], 1
    for name in shorts:
        if a == name and i + 1 < len(args):
            return args[i + 1], 2
        if a.startswith(name) and len(a) > len(name) and not a.startswith("--"):
            return a[len(name):], 1
    return None, 0


def gh_text(args, cwd):
    """The text a gh command publishes, or None when it publishes none."""
    if len(args) >= 3 and args[1] == "pr" and args[2] in GH_VERBS:
        title, body, i = None, None, 3
        while i < len(args):
            if args[i].startswith("--fill"):
                raise Unreadable("--fill publishes commit messages; give --title and --body-file")
            v, n = option(args, i, ["--title", "--subject"], ["-t"])
            if n:
                title = literal(v)
                i += n
                continue
            v, n = option(args, i, ["--body"], ["-b"])
            if n:
                body = literal(v)
                i += n
                continue
            v, n = option(args, i, ["--body-file"], ["-F"])
            if n:
                body = read_file(v, cwd)
                i += n
                continue
            i += 1
        return canonical([title, body]) or None
    if len(args) >= 2 and args[1] == "api" and any(re.search(r"(^|/)pulls(/\d+)?$", a) for a in args[2:]):
        parts, i = [], 2
        while i < len(args):
            if args[i] == "--input":
                raise Unreadable("gh api --input; publish with gh pr commands or -f body=")
            v, n = option(args, i, ["--field", "--raw-field"], ["-f", "-F"])
            if n:
                key, _, val = v.partition("=")
                if key in ("title", "body"):
                    parts.append(read_file(val[1:], cwd) if val.startswith("@") else literal(val))
                i += n
                continue
            i += 1
        return canonical(parts) or None
    return None


def upstream(repo_dir):
    if not REPOS.exists():
        return False
    try:
        url = subprocess.run(["git", "-C", repo_dir, "remote", "get-url", "origin"], capture_output=True,
                             text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return False
    url = re.sub(r"^(https?://|ssh://)?(git@)?", "", url).replace(":", "/").removesuffix(".git")
    patterns = [l.strip() for l in REPOS.read_text().splitlines() if l.strip() and not l.startswith("#")]
    return any(fnmatch.fnmatch(url, p) for p in patterns)


def git_texts(args, cwd):
    """The commit messages a git push from an upstream repo publishes: those of the commits it sends that no
    remote-tracking branch holds yet. A local commit publishes nothing, so it is never gated."""
    i, repo = 1, cwd
    while i < len(args) and args[i].startswith("-"):
        if args[i] == "-C" and i + 1 < len(args):
            p = os.path.expanduser(literal(args[i + 1]))
            repo = p if os.path.isabs(p) else os.path.join(repo, p)
            i += 2
        elif args[i] == "-c" and i + 1 < len(args):
            i += 2
        else:
            i += 1
    if i >= len(args) or args[i] != "push" or not upstream(repo):
        return []
    rest = [literal(a) for a in args[i + 1:]]
    flags = [a for a in rest if a.startswith("-")]
    if "--delete" in flags or "-d" in flags or "--tags" in flags:
        return []
    positional = [a for a in rest if not a.startswith("-")]
    if "--all" in flags or "--mirror" in flags:
        sources = ["--branches"]
    else:
        sources = [ref.lstrip("+").split(":", 1)[0] for ref in positional[1:]]
        sources = [src for src in sources if src] or (["HEAD"] if len(positional) <= 1 else [])
    if not sources:
        return []
    try:
        log = subprocess.run(["git", "-C", repo, "log", "--format=%B%x00", *sources, "--not", "--remotes"],
                             capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        raise Unreadable("cannot list the commits this push sends")
    if log.returncode:
        raise Unreadable(f"cannot list the commits this push sends: {log.stderr.strip()[:80]}")
    return [m.strip() for m in log.stdout.split("\0") if m.strip()]


def commands(command, cwd):
    """Each gh or git command in a shell command line, with the directory it runs in."""
    try:
        lex = shlex.shlex(command, posix=True, punctuation_chars=";&|()")
        lex.whitespace_split = True
        tokens = list(lex)
    except ValueError:
        if re.search(r"\bgh\s+(pr|api)\b|\bgit\b.*\bpush", command):
            raise Unreadable("the command line cannot be parsed; publish in a simple command of its own")
        return
    segment = []
    for tok in tokens + [";"]:
        if tok not in OPERATORS:
            segment.append(tok)
            continue
        if not any(t.endswith("coldread.py") for t in segment):
            start = 0
            for k, t in enumerate(segment + ["gh"]):
                if k == len(segment) or os.path.basename(t) in ("gh", "git", "cd"):
                    part = segment[start:k]
                    if part and os.path.basename(part[0]) == "cd" and len(part) > 1:
                        p = os.path.expanduser(part[1])
                        cwd = p if os.path.isabs(p) else os.path.join(cwd, p)
                    elif part and os.path.basename(part[0]) in ("gh", "git"):
                        yield part, cwd
                    start = k
        segment = []


def texts(command, cwd):
    out = []
    for args, where in commands(command, cwd):
        if os.path.basename(args[0]) == "gh":
            text = gh_text(args, where)
            if text:
                out.append(text)
        else:
            out.extend(git_texts(args, where))
    return out


HASH = {".py", ".sh", ".bash", ".zsh", ".rb", ".yml", ".yaml", ".toml", ".pl", ".r", ".ps1", ".cmake"}
HASH_NAMES = {"Makefile", "Dockerfile", "CMakeLists.txt"}
SLASH = {".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".cs", ".go", ".java", ".kt", ".kts", ".swift", ".c", ".h",
         ".cc", ".cpp", ".hpp", ".m", ".mm", ".rs", ".dart", ".php", ".scss", ".less", ".css", ".vue", ".svelte"}
MARKUP = {".html", ".xml", ".vue", ".svelte", ".xaml", ".csproj", ".props", ".targets", ".md"}


def comment(path, line):
    """The comment text on an added line of code, or None. A rough reading: it does not know about strings."""
    name, ext = os.path.basename(path), os.path.splitext(path)[1].lower()
    s = line.strip()
    found = None
    if ext in SLASH:
        if s.startswith(("//", "/*")) or (s.startswith("*") and not s.startswith("*/")):
            found = re.sub(r"^(/{2,3}!?|/\*+!?|\*+)\s?", "", s)
        elif m := re.search(r"\s//\s?(.*)$", s):
            found = m.group(1)
    if found is None and (ext in HASH or name in HASH_NAMES) and s.startswith("#") and not s.startswith("#!"):
        found = s.lstrip("#").strip()
    if found is None and ext in MARKUP and "<!--" in s:
        found = s.split("<!--", 1)[1]
    if found is None:
        return None
    found = re.sub(r"\s*(\*/|-->)\s*$", "", found).strip()
    return found if re.search(r"[A-Za-z]{2}", found) else None


def comments(repo, rng):
    """Each code comment the commits in rng add, as path:line: text. A..B is read as A...B: from where B left A."""
    if "..." not in rng:
        rng = rng.replace("..", "...", 1)
    diff = subprocess.run(["git", "-C", repo, "diff", "-U0", "--no-color", "--no-ext-diff", rng],
                          capture_output=True, text=True, check=True).stdout
    out, path, num = [], None, 0
    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@"):
            num = int(re.search(r"\+(\d+)", line).group(1))
        elif line.startswith("+") and path:
            text = comment(path, line[1:])
            if text:
                out.append(f"{path}:{num}: {text}")
            num += 1
    return out


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def hook():
    event = json.load(sys.stdin)
    command = (event.get("tool_input") or {}).get("command") or ""
    cwd = event.get("cwd") or os.getcwd()
    try:
        unread = [t for t in texts(command, cwd) if not (STAMPS / digest(t)).exists()]
    except Unreadable as e:
        print(f"coldread: blocked, {e}.", file=sys.stderr)
        sys.exit(2)
    if unread:
        first = unread[0].splitlines()[0][:80]
        print(f"coldread: blocked, this publishes text without a cold read (starting {first!r}). Run the coldread "
              f"skill on exactly this text, then: python3 ~/.claude/skills/coldread/coldread.py stamp -- "
              f"<this command>", file=sys.stderr)
        sys.exit(2)


def main():
    if sys.argv[1:2] == ["hook"]:
        return hook()
    if sys.argv[1:2] == ["comments"] and len(sys.argv) == 4:
        print("\n".join(comments(os.path.expanduser(sys.argv[2]), sys.argv[3])))
        return
    if len(sys.argv) > 3 and sys.argv[1] in ("stamp", "texts") and sys.argv[2] == "--":
        found = texts(shlex.join(sys.argv[3:]), os.getcwd())
        if not found:
            sys.exit("coldread: that command publishes no text the gate checks")
        for text in found:
            if sys.argv[1] == "texts":
                print(text)
                continue
            STAMPS.mkdir(parents=True, exist_ok=True)
            (STAMPS / digest(text)).write_text(json.dumps({"at": time.strftime("%Y-%m-%d %H:%M"),
                                                           "start": text.splitlines()[0][:80]}) + "\n")
            print(f"stamped: {text.splitlines()[0][:80]}")
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
