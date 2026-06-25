import sqlite3

conn = sqlite3.connect("predictor.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
percentile REAL,
category TEXT,
gender TEXT,
branch TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")