import sqlite3
conn=sqlite3.connect("tasks.db")
cursor=conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT NOT NULL,
        priority TEXT NOT NULL,
        done BOOLEAN NOT NULL DEFAULT 0
    )""")
conn.commit()
conn.close()
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()
cursor.execute("PRAGMA table_info(tasks)")
for col in cursor.fetchall():
    print(col)
conn.close()