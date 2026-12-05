---
name: coldread
description: Fresh agents with no context read a pull request before it is published (its title and description, its commit messages and the comments its commits add to the code) against the rules for each and flag what reads as model-written; a hook blocks publishing PR text and commit messages that were not read. Use before a PR is opened or edited, or commits pushed upstream, and for "/coldread <draft file, PR URL or nothing>".
argument-hint: <draft file, PR URL, or nothing for the text about to be published>
---

The writer reads what they meant into what they wrote, and so does anyone who followed the conversation: both approved
"the avatars show, were empty circles". A reader who knows nothing about the text sees only what is on the page.
What it looks for is text that reads as a language model wrote it; a person's slips, such as a typo, are not
findings.

Coldread is for pull requests only: the title and description, the commit messages, and the comments the commits add
to the code.

## What to read

The argument is one of:

- **A draft**, such as `drafts/moonfin-pr-avatars.md`: it holds the PR title and body (often in a ```` ```markdown ````
  block), the commit messages, and names the repo and branch (a line such as ``Branch: `moonfin` `fix/x` (origin/main
  a04c5f7f + 2 commits)``). Notes outside those blocks are for the writer, not for the reader.
- **A PR URL**: read its title and body with `gh pr view`, its commits with `gh pr view --json commits`, and check
  the branch out or fetch it for the comments.
- **Nothing**: the text the publish command about to run will carry (`coldread.py texts -- <command>` prints it).

From the repo and branch, read three things:

1. **The PR**: title and body, exactly as they will be posted. Rules: `genres/pr.md`.
2. **The commit messages** on the branch: `git -C <repo> log --format='%s%n%n%b' --reverse <base>..<branch>`.
   Rules: `genres/commit.md`. When the draft's commit messages and the branch's differ, tell the user which one is
   current; read the branch's.
3. **The code comments** the commits add: `python3 ~/.claude/skills/coldread/coldread.py comments <repo>
   <base>..<branch>` lists them as `path:line: text`. Open each file at that line and take the whole comment block,
   so a changed line comes with the sentence it continues. Rules: `genres/code-comment.md`.

The base is the upstream branch the PR goes into (usually `origin/main`). If the draft names no repo or branch, ask.

Take everything a person will read: titles, sentences, list items, test steps, the commit subject and body, comment
sentences. Leave out code blocks, commands, URLs, table cells, trailers and template lines nobody wrote. The unit is
a sentence, a list item or a title, not a line: join a sentence that wrapping split over several lines. Number the
units in the order they appear, exactly as they will be published, markdown and all.

Give the reader every unit of a block, so it sees what a sentence follows, but mark as "(context, do not judge)" the
ones that are not new: lines of a comment the branch did not change, and in a text that revises a published or
already read one, the unchanged sentences.

## The readers

Start one agent per kind (general-purpose, model sonnet), all at once: one for the PR, one for the commit messages,
one for the code comments. Give each only this prompt, its rules file and its numbered units. Never add what the text
is about, who wrote it or what it should say: that is the context the reader must not have.

> You are reading lines from a <kind> before it is published. You have no other context: judge only what is on the
> page. You are looking for text that reads as a language model wrote it: tangled, squeezed, or that you cannot read
> in one pass. The slips people make are not findings. A rule's example shows a kind of problem: a line that shares
> its words is not a finding for that. The rules for this kind of text follow the lines. For each numbered line answer
> OK or FLAG, and for FLAG a few words on which rule it breaks. Lines marked "(context, do not judge)" only show what
> comes before and after; skip them. No rewrites, no other commentary.

## After

Show the user every FLAG with its line, and for a code comment its `path:line`. Fix it, or say why it stands, but
never drop one silently. A fixed line is a new line: it goes to a new reader.

When every line is OK, or the user has seen each FLAG and decided, stamp the exact command that will publish the
text, then run that command:

```sh
python3 ~/.claude/skills/coldread/coldread.py stamp -- <the publish command>
```

The hook in `coldread.py` blocks `gh pr create|edit|merge`, and `git push` from the listed repos, without a stamp; a
push carries the messages of the commits no remote-tracking branch holds yet. A changed text needs a new read. Local
commits are not gated: read when publishing, not while developing. Code comments are not gated: they are read here, from the branch, before the PR is
opened. Never stamp a text that no reader has read.
