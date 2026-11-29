# Clip

> **Fictional demo project.** Clip is an invented tool used to test a support bot. Nothing here is a real product.

Clip is a command-line clipboard history manager. It runs a small background watcher that records everything you copy into a local SQLite database, and gives you commands to list, search, pin, and restore past entries.

```bash
pip install -e .
clip watch &        # start recording
clip list           # show recent entries
clip search "token" # find an entry
```

Current version: **0.4.2**. Supported: macOS and Linux (X11 and Wayland). Windows is not supported yet.

Docs: [Installation](docs/installation.md) · [Configuration](docs/configuration.md) · [Commands](docs/commands.md) · [Troubleshooting](docs/troubleshooting.md) · [FAQ](docs/faq.md)
