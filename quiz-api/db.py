import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "quiz-api.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS reponses")
    cur.execute("DROP TABLE IF EXISTS questions")
    cur.execute("""
        CREATE TABLE questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            text TEXT NOT NULL,
            image TEXT,
            position INTEGER NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE reponses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_id INTEGER NOT NULL,
            text TEXT NOT NULL,
            isCorrect INTEGER NOT NULL,
            FOREIGN KEY (question_id) REFERENCES questions(id)
        )
    """)
    conn.commit()
    conn.close()


def insert_question(question):
    conn = get_connection()
    cur = conn.cursor()
    # décaler les questions suivantes pour libérer la position
    cur.execute("UPDATE questions SET position = position + 1 WHERE position >= ?",
                (question.position,))
    cur.execute(
        "INSERT INTO questions (title, text, image, position) VALUES (?, ?, ?, ?)",
        (question.title, question.text, question.image, question.position),
    )
    question_id = cur.lastrowid
    for r in question.reponse:
        cur.execute(
            "INSERT INTO reponses (question_id, text, isCorrect) VALUES (?, ?, ?)",
            (question_id, r["text"], 1 if r["isCorrect"] else 0),
        )
    conn.commit()
    conn.close()
    return question_id


def count_questions():
    conn = get_connection()
    n = conn.execute("SELECT COUNT(*) FROM questions").fetchone()[0]
    conn.close()
    return n