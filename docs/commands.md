# Commands

| Command | Description |
|---|---|
| `clip watch` | Run the watcher in the foreground. Use `&` or a service manager to background it. |
| `clip list [-n N]` | Show the N most recent entries (default 20). Pinned entries are listed first and marked `*`. |
| `clip get ID` | Print the full text of an entry. |
| `clip search QUERY` | Find entries containing QUERY. |
| `clip pin ID` | Pin an entry so it is never trimmed by `max_entries`. |
| `clip clear` | Delete history. |
| `clip config` | Print the config file and database paths. |

Consecutive identical copies are stored once.
