# UI

Optional dimension for TUI and GUI code.

## What to look for

- **Hardcoded or drifting colors.** Read the existing palette constants
  and their meanings before adding a color. Colors belong in one theme
  module, and drawing code names semantic roles. A closed set of roles
  is an enum with a `color()` or `style()` method. New tints should
  match the lightness and saturation of existing colors.
- **Inconsistent keybindings and labels.** A key should mean the same
  thing across views (for example lowercase for the selected row,
  uppercase for all rows). No two keys should do the same job. Labels
  should state plainly what happens. Group related keys together and
  note the order in a comment.
- **Content distorted to fit the layout.** Fix the layout so content
  fits naturally.

## Scan entry points

1. Grep raw hex colors, ANSI codes or inline style literals outside the
   theme module.
2. List all keymaps and commands across views to check consistency and
   duplicates.
3. Render the TUI or page and inspect every affected state visually.

## Leave alone

- Intentional theme overrides or user-facing color options.
- Platform-standard keybindings inherited from the base mode or
  toolkit.
