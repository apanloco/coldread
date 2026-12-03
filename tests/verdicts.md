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
