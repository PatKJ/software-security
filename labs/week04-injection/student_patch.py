import re
import sqlite3

HOST_RE = re.compile(r"^[a-zA-Z0-9.-]{1,253}$")

def authenticate(conn: sqlite3.Connection, username: str, password: str):
    cur = conn.cursor()
    cur.execute(
        "SELECT username FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    row = cur.fetchone()
    return row[0] if row else None

def ping_argv(host: str) -> list[str]:
    if not host or host.startswith("-") or not HOST_RE.match(host):
        raise ValueError("Invalid host")
    return ["ping", "-c", "1", "--", host]