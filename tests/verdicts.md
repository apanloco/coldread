# Verdicts

Sentences a person judged, to check the rules against. A rule change should keep every reader answer matching the
verdict here. Kind: pr, commit, code-comment.

| Kind | Sentence | Verdict | Why |
|---|---|---|---|
| pr | Fix: Silo profile avatars are empty in the profile picker and top bar | FLAG | noun pile "Silo profile avatars" |
| pr | Silo profile avatars show as empty circles, for two reasons: | FLAG | noun pile; say "profile avatars from Silo" |
| pr | Profile picker: Silo's DiceBear avatar URLs end in `/svg` instead of `.svg`, so the renderer needs help understanding it's an SVG. | OK | "URLs ... it's" is a slip; the meaning is clear |
| pr | Top bar: `userImageUrl` builds Jellyfin's `/Users/{id}/Images/Primary`, which Silo doesn't have. | OK | code may build things; better still: what Moonfin does ("queries Jellyfin URLs even for Silo") |
| pr | AI: Claude Code (Claude Opus 5.5) found the causes and wrote the changes and this text. | FLAG | "and ... and"; the label and the model name are fine |
| commit | The top bar built Jellyfin's /Users/{id}/Images/Primary, which Silo doesn't have. | FLAG | the top bar cannot build anything |
| commit | Use the avatar Silo sent with the profile, as the profile picker does. | FLAG | reads as "the avatar-Silo": keep "that"; put the comparison in parentheses |
| commit | Treat a /svg path segment as SVG too. | OK | hard call, but one reading |
| any | The avatars show, were empty circles. | FLAG | cannot be parsed: show what? who were? |
| commit | The avatar in the top bar pointed to Jellyfin's /Users/{id}/Images/Primary, which Silo's own API doesn't have. | OK | the avatar, not the top bar, is the subject; a reader matched the top-bar example by its words |
| commit | Use the avatar that Silo sent with the profile. | OK | a reader called "sent with the profile" vague |
| code-comment | Silo's own API has no /Users/{id}/Images route. | OK | |
| code-comment | A Silo profile's avatar came with the profile, recorded as the profile's picture (Silo has no Users route). | FLAG | came from where, recorded by whom, and what the parenthesis explains |
| pr | (noun phrase) Silo's DiceBear avatar URLs | OK | not a noun pile: the possessive breaks the stack |
| commit | tests/verdicts.md lists the sentences a person has judged, to check the rules against. | FLAG | dangling "to check ... against"; "a person has judged" is vague (who, judged how?) |
