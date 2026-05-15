"""Femirins Memory: Lightweight persistent memory for AI agents."""

import sqlite3
from pathlib import Path
from typing import List, Optional


class Memory:
    """Persistent memory for AI agents using SQLite."""

    def __init__(self, db_path: str = "memory.db"):
        """Initialize the memory database."""
        self.db_path = Path(db_path)
        self._init_db()

    def _init_db(self) -> None:
        """Create the database table if it doesn't exist."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS memory (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
                """
            )

    def write(self, key: str, value: str) -> None:
        """Store a key-value pair in memory."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO memory (key, value) VALUES (?, ?)",
                (key, value),
            )

    def read(self, key: str) -> Optional[str]:
        """Retrieve a value from memory by key."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT value FROM memory WHERE key = ?", (key,))
            result = cursor.fetchone()
            return result[0] if result else None

    def query(self, pattern: str) -> List[str]:
        """Search for keys or values matching a pattern."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT key, value FROM memory WHERE key LIKE ? OR value LIKE ?",
                (f"%{pattern}%", f"%{pattern}%"),
            )
            return [f"{row[0]}: {row[1]}" for row in cursor.fetchall()]


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Femirins Memory CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Write command
    write_parser = subparsers.add_parser("write", help="Store a key-value pair")
    write_parser.add_argument("key", type=str, help="Memory key")
    write_parser.add_argument("value", type=str, help="Memory value")

    # Read command
    read_parser = subparsers.add_parser("read", help="Retrieve a value by key")
    read_parser.add_argument("key", type=str, help="Memory key")

    # Query command
    query_parser = subparsers.add_parser("query", help="Search memory by pattern")
    query_parser.add_argument("pattern", type=str, help="Search pattern")

    args = parser.parse_args()
    memory = Memory()

    if args.command == "write":
        memory.write(args.key, args.value)
        print(f"Stored: {args.key} -> {args.value}")
    elif args.command == "read":
        value = memory.read(args.key)
        print(value if value else "Key not found")
    elif args.command == "query":
        results = memory.query(args.pattern)
        print("\n".join(results) if results else "No matches found")