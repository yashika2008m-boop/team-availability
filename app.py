r"""Team Availability Tracker.

Run it:
    Windows:        python -m venv .venv
                    .venv\Scripts\python -m pip install -r requirements.txt
                    .venv\Scripts\python app.py
    macOS / Linux:  python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                    .venv/bin/python app.py
Test a failing save:  start with FAIL_PATCH=1  (see failure_testing.md)
"""
import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, jsonify, request

HERE = Path(__file__).parent
DB_PATH = HERE / "team.db"
FAIL_PATCH = os.environ.get("FAIL_PATCH") == "1"   # makes every PATCH fail, to test the page

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn, conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 0 CHECK (available IN (0, 1)))""")
        if conn.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 0:
            members = json.loads((HERE / "members.json").read_text(encoding="utf-8"))
            conn.executemany("INSERT INTO members (id, name, role, available) VALUES (?, ?, ?, ?)",
                             [(m[
