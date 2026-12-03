A comment in code: one line or a short block above or beside the code it explains. Its readers are developers who
open the file later, with the code in front of them and without the pull request.

Normal here, not a finding:

- terse comments: a phrase without a verb, such as "Fallback for older servers", or a list item.
- code, identifiers, units and numbers, with or without backticks.
- a tag the codebase uses, such as "TODO:" or "shortcut:".
- slips a person makes while typing: a typo, a plural noun followed by "it", a missing comma. The text is meant to
  read as a person wrote it, and these do. Such a slip is not "read two ways" when the meaning is still clear.
- lines marked "(context, do not judge)": they were there before.

A finding is:

- a sentence you cannot read in one pass: the first reading breaks and the page gives no other, because words the
  writer had in mind were never written, such as "the avatars show, were empty circles" (show what? who were?).
- a sentence that can be read two ways, where the reader cannot tell which was meant.
- a noun pile: three or more nouns stacked in front of the one they describe, such as "Silo profile avatars"
  (say "profile avatars from Silo"). A possessive breaks the stack: "Silo's DiceBear
  avatar URLs" is fine.
- a relative clause without "that" where a name follows the noun, so the two read as one, such as "the avatar
  Silo sent" (read as "the avatar-Silo").
- three or more items joined by "and ... and" instead of commas.
- a part of the screen, such as the top bar, a menu or a button, as the subject that does work only code can do,
  such as "the top bar built the URL". A thing on the screen that points to or shows something is fine, and so
  is a label naming where, such as "Top bar:" opening a list item.
- a thing given a mind or a will it does not have, such as a card that "hears" or "learns", or a strip that "knows".
- the history of the change: what the code did before, the bug it fixes, or "now"; that belongs in the commit.
- a comment that says again what the next line of code plainly says.
