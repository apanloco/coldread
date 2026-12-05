# Coldread

A Claude Code skill that checks a pull request before it is published, looking for text that reads as a language
model wrote it. Fresh agents that know nothing about the text read the PR's title and description, its commit
messages and the comments its commits add to the code, each against its own rules, and flag what breaks them. The
writer reads what they meant into what they wrote; a reader with no context sees only what is on the page.

A hook makes the read hard to skip: it blocks `gh pr create|edit|merge` with a title or body, and `git push` from
the repos you list (for the messages of the commits it sends), unless that exact text has been read. Local commits
are not gated, so nothing is polished before it is published. Code comments are not gated; the skill reads them from
the branch.

## Install

```sh
git clone git@github.com:apanloco/coldread.git
ln -s "$PWD/coldread/skill" ~/.claude/skills/coldread
```

Add the hook to `~/.claude/settings.json`:

```json
"PreToolUse": [
  { "matcher": "Bash", "hooks": [ { "type": "command", "command": "python3 ~/.claude/skills/coldread/coldread.py hook" } ] }
]
```

List the repos whose commit messages are published in `~/.config/coldread/repos`, one origin URL glob per line,
such as `github.com/jellyfin/*`.

## Use

```
/coldread drafts/my-pr.md
/coldread https://github.com/<owner>/<repo>/pull/123
/coldread
```

A draft is a file that holds the PR text and commit messages and names the repo and branch; coldread reads the
commits and code comments from that branch. Without an argument it reads the text about to be published.

## Layout

- `skill/SKILL.md`: what to read and how to start the readers.
- `skill/genres/`: the rules for each kind of text (`pr.md`, `commit.md`, `code-comment.md`): what is normal there
  and what is a finding.
- `skill/coldread.py`: the stamp, the hook, and `comments`, which lists the code comments a branch adds.
