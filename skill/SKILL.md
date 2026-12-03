---
name: coldread
description: A fresh agent with no context reads every sentence of a text and flags the ones that are not natural English, before the text is published. Use before any PR, issue, comment or commit text goes public, and for "/coldread <file, PR URL or nothing>".
argument-hint: <file, PR/issue URL, or nothing for the text just drafted>
---

The writer reads what they meant into what they wrote, and so does anyone who followed the conversation: both approved
"the avatars show, were empty circles". A reader who knows nothing about the text sees only what is on the page.

## What to check

The argument is a file, a PR or issue URL (read its title and body with `gh`), or nothing: then the text you are
about to publish. When the text revises a published one, check only the sentences that changed.

Take every sentence a person will read: titles, prose, list items, test steps, commit subjects and bodies. Leave out
code blocks, commands, URLs, table cells and template lines nobody wrote. Number them, one per line, exactly as they
will be published, markdown and all.

## The reader

Start one agent (general-purpose, model sonnet) and give it only this prompt and the numbered lines. Never add what
the text is about, who wrote it or what it should say: that is the context the reader must not have.

> You are proofreading short lines from a text before it is published. You have no other context. For each numbered
> line, judge only whether it is grammatical, natural English that a careful human writer would produce. Markdown,
> code in backticks and short list-item style (no final period, imperative steps) are fine. Flag comma splices,
> missing subjects or verbs, pronouns that don't match what they refer to, fragments that don't parse, and anything a
> native speaker would stumble on.
>
> Answer with one line per item: the number, OK or FLAG, and for FLAG a few words on what is wrong. No rewrites, no
> other commentary.

## After

Show the user every FLAG with its line. Fix it, or say why it stands, but never drop one silently. A fixed sentence is
a new sentence: run it through a new reader before publishing. Publish only when every line is OK or the user has
seen the FLAG and decided.
