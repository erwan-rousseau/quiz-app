import os
import hashlib

from flask import Flask, request
from flask_cors import CORS

import jwt_utils
import db
from Question import Question

app = Flask(__name__)
CORS(app)

# Créer la base (tables) au premier lancement si le fichier n'existe pas encore
if not os.path.exists(db.DB_PATH):
    db.init_db()


def check_auth():
    """Vérifie l'en-tête Authorization: Bearer <token>. Renvoie True si le token est valide."""
    header = request.headers.get('Authorization')
    if not header or not header.startswith("Bearer "):
        return False
    try:
        jwt_utils.decode_token(header.split(" ")[1])
        return True
    except jwt_utils.JwtError:
        return False


@app.route('/')
def hello_world():
    x = 'world'
    return f"Hello, {x}"


@app.route('/quiz-info', methods=['GET'])
def GetQuizInfo():
    return {"size": db.count_questions(), "scores": []}, 200


@app.route('/login', methods=['POST'])
def PostLogin():
    payload = request.get_json()
    tried_password = payload['password'].encode('UTF-8')
    hashed = hashlib.md5(tried_password).digest()
    if hashed == b'\t\x8fk\xcdF!\xd3s\xca\xdeN\x83&\'\xb4\xf6':
        return {"token": jwt_utils.build_token()}, 200
    else:
        return 'Unauthorized', 401


@app.route('/questions', methods=['POST'])
def AddQuestion():
    if not check_auth():
        return 'Unauthorized', 401
    try:
        question = Question.from_json(request.get_json())
    except (KeyError, TypeError):
        return 'Bad request', 400
    question_id = db.insert_question(question)
    return {"id": question_id}, 200


@app.route('/rebuild-db', methods=['POST'])
def RebuildDb():
    if not check_auth():
        return 'Unauthorized', 401
    db.init_db()
    return 'Ok', 200


if __name__ == "__main__":
    app.run()