# Changelog

## Unreleased
- `clip search` is now case-insensitive (`clip search hello` finds `Hello World`).

## 0.4.2
- Fixed `clip list` showing entries in the wrong order after `clip pin`.
- `clip watch` now skips empty clipboard contents.

## 0.4.1
- Added `redact_patterns` config option.
- Added Wayland support via `wl-clipboard`.

## 0.4.0
- Added `clip pin` and `clip search`.
- Config file moved to `~/.config/clip/config.toml`.

## 0.3.0
- First public release: `watch`, `list`, `get`, `clear`.
