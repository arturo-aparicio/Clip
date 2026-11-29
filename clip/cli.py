"""Command-line entry point."""
import argparse

from .config import CONFIG_PATH, load_config
from .store import Store
from .watcher import watch


def _preview(text: str, width: int = 60) -> str:
    return text.replace("\n", " ")[:width]


def main(argv=None):
    p = argparse.ArgumentParser(prog="clip")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("watch")
    l = sub.add_parser("list"); l.add_argument("-n", type=int, default=20)
    g = sub.add_parser("get"); g.add_argument("id", type=int)
    s = sub.add_parser("search"); s.add_argument("query")
    pi = sub.add_parser("pin"); pi.add_argument("id", type=int)
    sub.add_parser("clear")
    sub.add_parser("config")
    args = p.parse_args(argv)

    cfg = load_config()
    if args.cmd == "watch":
        watch(cfg)
        return
    if args.cmd == "config":
        print(f"Config file: {CONFIG_PATH}\nDatabase:    {cfg.storage_path}")
        return

    store = Store(cfg.storage_path, cfg.max_entries)
    if args.cmd == "list":
        for i, text, pinned in store.list(args.n):
            print(f"{i:>4} {'*' if pinned else ' '} {_preview(text)}")
    elif args.cmd == "get":
        print(store.get(args.id) or "No such entry")
    elif args.cmd == "search":
        for i, text, pinned in store.search(args.query):
            print(f"{i:>4} {'*' if pinned else ' '} {_preview(text)}")
    elif args.cmd == "pin":
        print("Pinned" if store.pin(args.id) else "No such entry")
    elif args.cmd == "clear":
        store.clear()
        print("History cleared")


if __name__ == "__main__":
    main()
