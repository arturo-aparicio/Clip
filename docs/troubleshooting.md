# Troubleshooting

**`clip watch` exits immediately on Linux.** Install `xclip` (X11) or `wl-clipboard` (Wayland). See [Installation](installation.md).

**Nothing is being recorded.** Make sure `clip watch` is still running, and check that `ignore_apps` and `redact_patterns` aren't filtering your copies.

**My config changes have no effect.** Clip only reads `~/.config/clip/config.toml`. Run `clip config` to confirm the path.

**Where is my history?** Run `clip config` and look at the Database line.
