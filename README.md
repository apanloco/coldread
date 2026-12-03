# Coldread

A Claude Code skill that checks text before it is published. A fresh agent that knows nothing about the text reads
every sentence and flags the ones that are not natural English. The writer reads what they meant into what they
wrote; a reader with no context sees only what is on the page.

## Install

```sh
git clone git@github.com:apanloco/coldread.git
ln -s "$PWD/coldread/skill" ~/.claude/skills/coldread
```

## Use

```
/coldread drafts/my-pr.md
/coldread https://github.com/<owner>/<repo>/pull/123
/coldread
```

Without an argument it checks the text Claude is about to publish.
