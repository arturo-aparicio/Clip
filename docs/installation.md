# Installation

Requirements: Python 3.11 or newer.

```bash
git clone https://github.com/OWNER/Clip.git
cd Clip
pip install -e .
```

## Platform dependencies

| Platform | Needs |
|---|---|
| macOS | Nothing extra (uses `pbpaste`) |
| Linux, X11 | `xclip` |
| Linux, Wayland | `wl-clipboard` (provides `wl-paste`) |
| Windows | Not supported yet |

Verify with `clip config`, which prints the config and database paths.
