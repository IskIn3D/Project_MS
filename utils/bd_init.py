import sqlite3

conn = sqlite3.connect('./data/data.db')

conn.execute("""
    CREATE TABLE IF NOT EXISTS data_source (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL
    );
""")
conn.execute("""
    CREATE TABLE IF NOT EXISTS data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source INT NOT NULL,
    hour INT NOT NULL,
    trafic INT NOT NULL
    );
""")
conn.commit()
conn.close()