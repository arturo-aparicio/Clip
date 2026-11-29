"""SQLite-backed history store."""
import sqlite3
import time
from pathlib import Path


class Store:
    def __init__(self, path: str, max_entries: int = 500):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path)
        self.max_entries = max_entries
        self.db.execute(
            """CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at REAL NOT NULL,
                pinned INTEGER NOT NULL DEFAULT 0)"""
        )

    def add(self, text: str):
        last = self.db.execute(
            "SELECT text FROM entries ORDER BY id DESC LIMIT 1"
        ).fetchone()
        if last and last[0] == text:  # only skips *consecutive* duplicates
            return None
        cur = self.db.execute(
            "INSERT INTO entries (text, created_at) VALUES (?, ?)",
            (text, time.time()),
        )
        self._trim()
        self.db.commit()
        return cur.lastrowid

    def _trim(self):
        self.db.execute(
            "DELETE FROM entries WHERE pinned = 0 AND id NOT IN "
            "(SELECT id FROM entries ORDER BY id DESC LIMIT ?)",
            (self.max_entries,),
        )

    def list(self, limit: int = 20):
        return self.db.execute(
            "SELECT id, text, pinned FROM entries ORDER BY pinned DESC, id DESC LIMIT ?",
            (limit,),
        ).fetchall()

    def get(self, entry_id: int):
        row = self.db.execute(
            "SELECT text FROM entries WHERE id = ?", (entry_id,)
        ).fetchone()
        return row[0] if row else None

    def search(self, query: str):
        # case-insensitive substring match
        return self.db.execute(
            "SELECT id, text, pinned FROM entries WHERE instr(lower(text), lower(?)) > 0 ORDER BY id DESC",
            (query,),
        ).fetchall()

    def pin(self, entry_id: int) -> bool:
        cur = self.db.execute("UPDATE entries SET pinned = 1 WHERE id = ?", (entry_id,))
        self.db.commit()
        return cur.rowcount > 0

    def clear(self):
        self.db.execute("DELETE FROM entries")  # also removes pinned entries
        self.db.commit()
