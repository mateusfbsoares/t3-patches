# Alternate Send Modifiers

While a turn is running, the composer's send button previews and triggers the alternate dispatch action (Queue instead of Steer, or Steer instead of Queue) only when the modifiers held match the active `composer.sendAlternate` keybinding.

Officially, the send button always checks `Ctrl` (`⌘` on macOS), even when `composer.sendAlternate` is bound to `Ctrl+Shift+Enter` (`⌘+Shift+Enter` on macOS). With this patch:

- Holding nothing, `Ctrl` alone, or `Shift` alone keeps the default action (Steer) when `composer.sendAlternate` uses `mod+shift+enter`.
- Holding `Ctrl+Shift` previews and clicks the alternate action (Queue), and the tooltip shows the matching click modifier (`Ctrl+Shift-click`).
- Default `mod+enter` bindings keep their existing `Ctrl` / `⌘` behavior.

Run `./install.sh alternate-send-modifiers` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** upstream matches the send button's modifier preview and click handling against the configured `composer.sendAlternate` shortcut.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/alternate-send-modifiers)
