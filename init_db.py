import sqlite3

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

cursor.execute(
    """
     CREATE TABLE students (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT NOT NULL,
      email TEXT NOT NULL,
      department TEXT NOT NULL,
      cgpa DECIMAL(3,2)
     )
"""
)

conn.commit()
conn.close()

print("Database creation is successful")