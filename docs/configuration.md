# Configuration

Clip reads `~/.config/clip/config.toml`. If the file is missing, defaults are used. Unknown keys are ignored.

```toml
max_entries = 500
poll_interval_ms = 250
storage_path = "~/.local/share/clip/history.db"
ignore_apps = ["1Password", "Bitwarden"]
redact_patterns = ["\\b\\d{16}\\b"]
```

| Key | Default | Meaning |
|---|---|---|
| `max_entries` | 500 | Maximum unpinned entries kept. Oldest are deleted first. |
| `poll_interval_ms` | 250 | How often the watcher checks the clipboard. |
| `storage_path` | `~/.local/share/clip/history.db` | SQLite database location. |
| `ignore_apps` | `[]` | Don't record copies made while these apps are frontmost. **macOS only.** |
| `redact_patterns` | `[]` | Python regexes. Matches are replaced with `[REDACTED]` before saving. |

History is stored **unencrypted** in the SQLite file.
