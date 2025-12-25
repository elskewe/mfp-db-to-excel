import sqlite3
from pathlib import Path

def read(path: Path):
    con = sqlite3.connect(path)
    cur = con.cursor()

    res = cur.execute("SELECT * FROM food_entries").fetchall()