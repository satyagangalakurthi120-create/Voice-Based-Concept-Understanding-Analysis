import sqlite3

DB_NAME = "database/vbcua.db"

def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evaluations(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT,
            transcript TEXT,
            score REAL,
            feedback TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_evaluation(topic, transcript, score, feedback):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO evaluations(topic, transcript, score, feedback)
        VALUES (?, ?, ?, ?)
    """, (topic, transcript, score, feedback))

    conn.commit()
    conn.close()