A pull request: a title, a summary of what was broken and what changes, the repo's template sections, test steps,
and often a line disclosing AI help. Its readers are maintainers deciding whether to merge it.

Normal here, not a finding:

- headings, template checkboxes, and list items or test steps without a final period.
- a setup line under Testing without a verb, such as "LG C1 with Silo".
- code, paths and identifiers in backticks.
- a title that names the bug briefly, such as "Fix: profile avatars from Silo are empty".
- slips a person makes while typing: a typo, a plural noun followed by "it", a missing comma. The text is meant to
  read as a person wrote it, and these do. Such a slip is not "read two ways" when the meaning is still clear.
- the line disclosing AI help naming the tool and the model; that is what the line is for.

A finding is:

- a sentence you cannot read in one pass: the first reading breaks and the page gives no other, because words the
  writer had in mind were never written, such as "the avatars show, were empty circles" (show what? who were?).
- a sentence that can be read two ways, where the reader cannot tell which was meant.
- words squeezed out to be terse: a missing subject, verb or article, or a clause that leaves out its verb because
  an earlier clause had it.
- notation written as prose: "Before: X. After: Y", "X -> Y", or a label such as "Bug:" or "Fix:" opening a
  sentence.
- note style: a summary sentence without its articles or verbs.
- a test step that is not an action followed by what you see.
- an instruction that starts with where or when instead of what to do, such as "In the menu, turn on X".
- a key, button or setting as the one who acts, such as "Back always focused #".
- a PR that says how the code works but nowhere what the user sees. Naming the cause in code terms, such as the
  function and the URL it builds, is fine once the user's side is said.
- the story of how the bug was found, praise for the change, or the same fact said twice.
- a detail, such as a model number, version or commit, that nothing else in the text needs.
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
