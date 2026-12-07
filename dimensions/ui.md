# UI

Optional dimension for TUI and GUI code. Check visual role consistency,
keybindings, and layout fit. Check the language guide for toolkit
idioms if present.

## What to look for

- **Hardcoded or drifting colors.** Keep colors in one theme module,
  name semantic roles in drawing code, and match the lightness and
  saturation of existing theme colors when adding tints.
- **Inconsistent keybindings and labels.** Give each key one meaning
  across views (for example, lowercase for one item and uppercase for
  all items), assign one key per action, group related keys, and label
  each action plainly.
- **Content distorted to fit the layout.** When text truncates, wraps
  awkwardly, or gets abbreviated to fit, fix the layout so content fits
  naturally.

## How to scan

1. Search for raw color values, terminal escape codes, or inline style
   literals outside the theme module.
2. List keybinding tables and commands across views to spot inconsistent
   bindings or duplicate actions.
3. Render the interface and visually inspect every affected state.

## Leave alone

- User-facing color options and intentional theme overrides.
- Platform-standard keybindings inherited from the host toolkit or
  environment.
