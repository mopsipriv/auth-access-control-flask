import sqlite3
import os

BASE_DIR=os.path.dirname(os.path.abspath(__file__))
DB_PATH=os.path.join(BASE_DIR,"initials.db")

con=sqlite3.connect(DB_PATH)
cur=con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY,
    username TEXT,
    password TEXT,
    role TEXT
)
""")

cur.executemany(
    "INSERT INTO users VALUES(?, ?, ?, ?)",
    [
        (99,"user1","mopsihello","user"),
        (51,"user2","privetvsem","user"),
        (14,"user3","irkkfdlqaf","user"),
        (5,"user4","kgkdgkj535","user"),
        (16,"user5","jgsdfajds2451","user"),
        (1,"admin","xdxdxdxd1","admin")
    ]
)

con.commit()
con.close()
