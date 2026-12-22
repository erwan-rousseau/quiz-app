import json
import sqlite3
import os
from datetime import datetime

from Question import Question

DB_PATH = os.path.join(os.path.dirname(__file__), "quiz-api.db")
QUESTIONS_PATH = os.path.join(os.path.dirname(__file__), "questions.json")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Supprime puis recrée toutes les tables (base vide)."""
    conn = get_connection()
    conn.execute("DROP TABLE IF EXISTS reponses")
    conn.execute("DROP TABLE IF EXISTS questions")
    conn.execute("DROP TABLE IF EXISTS participations")
    conn.commit()
    conn.close()
    create_tables()


def create_tables():
    #Crée les tables qui n'existent pas encore, sans toucher aux données.
    conn = get_connection()
    cur = conn.cursor()
    new_db = cur.execute("SELECT 1 FROM sqlite_master WHERE name = 'questions'").fetchone() is None
    cur.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            text TEXT NOT NULL,
            image TEXT,
            position INTEGER NOT NULL,
            comment TEXT
        )
    """)
    # base créée avant l'ajout des commentaires : on ajoute la colonne sans perdre les questions
    columns = [c["name"] for c in cur.execute("PRAGMA table_info(questions)")]
    if "comment" not in columns:
        cur.execute("ALTER TABLE questions ADD COLUMN comment TEXT")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS reponses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_id INTEGER NOT NULL,
            text TEXT NOT NULL,
            isCorrect INTEGER NOT NULL,
            FOREIGN KEY (question_id) REFERENCES questions(id)
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS participations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            playerName TEXT NOT NULL,
            score INTEGER NOT NULL,
            date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
    # base toute neuve (nouveau container, nouveau PC) : on y met les questions du quiz
    if new_db:
        load_questions()


def load_questions():
    """Ajoute les questions de questions.json dans la base."""
    if not os.path.exists(QUESTIONS_PATH):
        return
    with open(QUESTIONS_PATH, encoding="utf-8") as f:
        for data in json.load(f):
            insert_question(Question.from_json(data))


def save_questions():
    """Copie les questions de la base dans questions.json. Renvoie leur nombre."""
    questions = [q.to_json() for q in get_all_questions()]
    if not questions:
        return 0  # base vide : on garde le fichier existant
    for q in questions:
        del q["id"]  # la nouvelle base donnera ses propres id
    with open(QUESTIONS_PATH, "w", encoding="utf-8") as f:
        json.dump(questions, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return len(questions)


def insert_reponses(cur, question_id, reponses):
    for r in reponses:
        cur.execute(
            "INSERT INTO reponses (question_id, text, isCorrect) VALUES (?, ?, ?)",
            (question_id, r["text"], 1 if r["isCorrect"] else 0),
        )


def insert_question(question):
    conn = get_connection()
    cur = conn.cursor()
    # décaler les questions suivantes pour libérer la position
    cur.execute("UPDATE questions SET position = position + 1 WHERE position >= ?",
                (question.position,))
    cur.execute(
        "INSERT INTO questions (title, text, image, position, comment) VALUES (?, ?, ?, ?, ?)",
        (question.title, question.text, question.image, question.position, question.comment),
    )
    question_id = cur.lastrowid
    insert_reponses(cur, question_id, question.reponse)
    conn.commit()
    conn.close()
    return question_id


def count_questions():
    conn = get_connection()
    n = conn.execute("SELECT COUNT(*) FROM questions").fetchone()[0]
    conn.close()
    return n


def row_to_question(conn, row):
    #Construit une Question, avec ses réponses, à partir d'une ligne SQL.
    rows = conn.execute(
        "SELECT text, isCorrect FROM reponses WHERE question_id = ? ORDER BY id",
        (row["id"],)).fetchall()
    reponses = [{"text": r["text"], "isCorrect": bool(r["isCorrect"])} for r in rows]
    question = Question(row["title"], row["text"], row["image"], row["position"], reponses,
                        row["comment"] or "")
    question.setId(row["id"])
    return question


def get_question_by_id(question_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM questions WHERE id = ?", (question_id,)).fetchone()
    question = row_to_question(conn, row) if row else None
    conn.close()
    return question


def get_question_by_position(position):
    conn = get_connection()
    row = conn.execute("SELECT * FROM questions WHERE position = ?", (position,)).fetchone()
    question = row_to_question(conn, row) if row else None
    conn.close()
    return question


def get_all_questions():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM questions ORDER BY position").fetchall()
    questions = [row_to_question(conn, row) for row in rows]
    conn.close()
    return questions


def update_question(old, question):
    #Remplace la question old (lue en base) par question, en décalant les autres.
    conn = get_connection()
    cur = conn.cursor()
    if question.position < old.position:
        # elle remonte : celles qu'elle dépasse reculent d'un cran
        cur.execute("UPDATE questions SET position = position + 1 WHERE position >= ? AND position < ?",
                    (question.position, old.position))
    elif question.position > old.position:
        # elle descend : celles qu'elle dépasse avancent d'un cran
        cur.execute("UPDATE questions SET position = position - 1 WHERE position > ? AND position <= ?",
                    (old.position, question.position))
    cur.execute("UPDATE questions SET title = ?, text = ?, image = ?, position = ?, comment = ? WHERE id = ?",
                (question.title, question.text, question.image, question.position, question.comment, old.id))
    cur.execute("DELETE FROM reponses WHERE question_id = ?", (old.id,))
    insert_reponses(cur, old.id, question.reponse)
    conn.commit()
    conn.close()


def delete_question(question):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM reponses WHERE question_id = ?", (question.id,))
    cur.execute("DELETE FROM questions WHERE id = ?", (question.id,))
    # refermer le trou dans les positions
    cur.execute("UPDATE questions SET position = position - 1 WHERE position > ?",
                (question.position,))
    conn.commit()
    conn.close()


def delete_all_questions():
    conn = get_connection()
    conn.execute("DELETE FROM reponses")
    conn.execute("DELETE FROM questions")
    conn.commit()
    conn.close()


def insert_participation(player_name, score):
    conn = get_connection()
    conn.execute("INSERT INTO participations (playerName, score, date) VALUES (?, ?, ?)",
                 (player_name, score, datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
    conn.commit()
    conn.close()


def get_scores():
    conn = get_connection()
    rows = conn.execute(
        "SELECT playerName, score, date FROM participations ORDER BY score DESC, id").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_all_participations():
    conn = get_connection()
    conn.execute("DELETE FROM participations")
    conn.commit()
    conn.close()
