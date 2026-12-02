# UI code

- **Use the existing palette.** Read its constants and their meaning
  before adding a colour. Colours live in one theme module, and drawing
  code names a role. A closed set of roles is an enum with a `color()` or
  `style()` method. New tints match the lightness and saturation of the
  existing soft colours.
- **Group related items.** Keys of one kind go together, with the order
  stated in a comment.
- **Keys are consistent.** A letter means the same on every tab.
  Lowercase acts on the selected row, uppercase on all rows. No two keys
  do the same job. Labels say plainly what happens.
- **Don't change content to fit the layout.** Change the layout.
- **Look at it.** Render the TUI (pty → ANSI → HTML → PNG) or the page,
  crop to the change and check every affected state.
