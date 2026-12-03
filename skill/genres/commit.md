A commit message: a subject line, a blank line, and a body, often followed by trailers such as Co-Authored-By. The
body is a bullet list with one line per change, or one or two short sentences. Its readers meet it in git log and
git blame, years later, without the pull request.

Normal here, not a finding:

- a subject line with a prefix the repo uses, such as "Fix:" or "feat(trickplay):", and no final period.
- a subject line that names two changes when the commit makes two.
- a short lead-in to the list, such as "Adds two things:", and list items without a final period.
- body lines wrapped at about 72 characters.
- trailers such as "Co-Authored-By: ..."; do not judge them.
- slips a person makes while typing: a typo, a plural noun followed by "it", a missing comma. The text is meant to
  read as a person wrote it, and these do. Such a slip is not "read two ways" when the meaning is still clear.

A finding is:

- a sentence you cannot read in one pass: the first reading breaks and the page gives no other, because words the
  writer had in mind were never written, such as "the avatars show, were empty circles" (show what? who were?).
- a sentence that can be read two ways, where the reader cannot tell which was meant.
- words squeezed out to be terse: a missing subject, verb or article, or a clause that leaves out its verb because
  an earlier clause had it.
- a body that walks through the files, functions or steps of the diff instead of saying what changes and why.
- what was tested or how; the pull request is the place for that.
- notation or note style in the body, such as "Before: X. After: Y" or sentences without their articles or verbs.
- the story of the bug, or the same thing explained twice.
- a noun pile: three or more nouns stacked in front of the one they describe, such as "Silo profile avatars"
  (say "profile avatars from Silo"), in titles too. A possessive breaks the stack: "Silo's DiceBear
  avatar URLs" is fine.
- a relative clause without "that" where a name follows the noun, so the two read as one, such as "the avatar
  Silo sent" (read as "the avatar-Silo").
- three or more items joined by "and ... and" instead of commas, such as "found the causes and wrote the changes
  and this text".
- a part of the screen, such as the top bar, a menu or a button, as the subject that does work only code can do,
  such as "the top bar built the URL". A thing on the screen that points to or shows something is fine, and so
  is a label naming where, such as "Top bar:" opening a list item.
