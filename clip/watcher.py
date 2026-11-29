"""Clipboard polling loop."""
import os
import platform
import re
import subprocess
import time

from .config import Config
from .store import Store


def read_clipboard() -> str:
    system = platform.system()
    if system == "Darwin":
        cmd = ["pbpaste"]
    elif system == "Linux":
        if os.environ.get("WAYLAND_DISPLAY"):
            cmd = ["wl-paste", "--no-newline"]
        else:
            cmd = ["xclip", "-selection", "clipboard", "-o"]
    else:
        raise RuntimeError(f"Unsupported platform: {system}")
    return subprocess.run(cmd, capture_output=True, text=True, timeout=2).stdout


def active_app():
    """Name of the frontmost app. Only implemented on macOS."""
    if platform.system() != "Darwin":
        return None
    script = 'tell application "System Events" to get name of first process whose frontmost is true'
    out = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    return out.stdout.strip() or None


def redact(text: str, patterns: list[str]) -> str:
    for p in patterns:
        text = re.sub(p, "[REDACTED]", text)
    return text


def watch(config: Config):
    store = Store(config.storage_path, config.max_entries)
    while True:
        text = read_clipboard()
        if text and active_app() not in config.ignore_apps:
            store.add(redact(text, config.redact_patterns))
        time.sleep(config.poll_interval_ms / 1000)
