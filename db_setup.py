# db_setup.py
import sqlite3

DB_PATH = "database.db"

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

# Table to store uploaded images
c.execute("""
CREATE TABLE IF NOT EXISTS uploads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    filepath TEXT,
    upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Table to store predictions & recommended recipes
c.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    upload_id INTEGER,
    detected TEXT,
    perfect TEXT,
    good TEXT,
    creative TEXT,
    run_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(upload_id) REFERENCES uploads(id)
)
""")

conn.commit()
conn.close()
print("✅ Database setup complete: database.db")
