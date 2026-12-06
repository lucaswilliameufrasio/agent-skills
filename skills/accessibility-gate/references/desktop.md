# Desktop accessibility gate

Desktop apps expose an accessibility tree that assistive technology consumes.
Verify that tree and the keyboard journey, not only the rendered pixels.

## Tools per platform

| Platform | Screen reader | Tree inspection |
| --- | --- | --- |
| Windows | Narrator, NVDA | Accessibility Insights, Inspect |
| macOS | VoiceOver | Accessibility Inspector |
| Linux | Orca | Accerciser (AT-SPI) |

For Electron and Tauri apps, check the platform tree and the web view inside it;
a correct DOM does not guarantee the host exposes it.

## What to verify

- **Names, roles and states:** controls expose a name, role and value; custom
  widgets use the platform's accessibility API instead of drawing their own
  semantics.
- **Keyboard:** every action reachable without a mouse, in visual order, with a
  visible focus ring. Menus, dialogs and side panels move focus in and return it.
- **Shortcuts:** documented, not conflicting with screen-reader keys, and
  discoverable.
- **Text and scaling:** the app respects the system text size and display
  scaling; no fixed pixel layout clips labels.
- **Contrast and targets:** text meets WCAG AA against the real surface, and
  clickable targets meet the platform minimum.
- **Motion and sound:** reduced-motion respected, no audio-only feedback, and
  notifications available through the accessibility tree.

## Procedure

1. Complete the main journey with the keyboard only; record focus order and
   every place focus disappears.
2. Repeat with the screen reader, noting the announcement for the primary
   action and for one error state.
3. Inspect the tree for one custom component; if it is a generic pane with no
   role, the assistive technology cannot describe it.
4. Fix shared components, then re-run the journey and keep the tree excerpt.

## Evidence

- Accessibility tree excerpt (name, role, state) for the main controls.
- Keyboard-only recording or screenshots with the focus indicator visible.
- Screen reader announcements for the primary action and an error.
- OS, app version and assistive-technology version.

Custom-drawn canvases and game-like interfaces often expose nothing to the tree.
Report that explicitly and propose a keyboard/alternative path instead of
claiming coverage.
