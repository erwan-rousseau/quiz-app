import hashlib

from flask import Flask, request
from flask_cors import CORS

import jwt_utils
import db
from Question import Question

# Création de l'application Flask
app = Flask(__name__)
# Autorise les requêtes venant d'un autre domaine/port (nécessaire pour que le front puisse appeler l'API)
CORS(app)

# Créer les tables manquantes au lancement (le fichier peut exister mais être vide, avec Docker)
db.create_tables()


def check_auth():
    header = request.headers.get('Authorization')
    if not header or not header.startswith("Bearer "):
        return False
    try:
        jwt_utils.decode_token(header.split(" ")[1])
        return True
    except jwt_utils.JwtError:
        return False


# Route de test : permet de vérifier que le serveur tourne
@app.route('/')
def hello_world():
    x = 'world'
    return f"Hello, {x}"


# Infos générales du quiz : nombre de questions et liste des scores
@app.route('/quiz-info', methods=['GET'])
def GetQuizInfo():
    return {"size": db.count_questions(), "scores": db.get_scores()}, 200


# Connexion de l'administrateur : renvoie un token JWT si le mot de passe est bon
@app.route('/login', methods=['POST'])
def PostLogin():
    payload = request.get_json()
    tried_password = payload['password'].encode('UTF-8')
    hashed = hashlib.md5(tried_password).digest()
    if hashed == bytes.fromhex("d278077bbfe7285a144d4b5b11adb9cf"):
        return {"token": jwt_utils.build_token()}, 200
    else:
        return 'Unauthorized', 401


# Ajouter une question (réservé à l'admin)
@app.route('/questions', methods=['POST'])
def AddQuestion():
    if not check_auth():
        return 'Unauthorized', 401
    try:
        # Transforme le JSON reçu en objet Question
        question = Question.from_json(request.get_json())
    except (KeyError, TypeError, ValueError):
        # Un champ manque ou a un mauvais type
        return 'Bad request', 400
    if not 1 <= question.position <= db.count_questions() + 1:
        return 'Bad request', 400
    question_id = db.insert_question(question)
    return {"id": question_id}, 200


# Récupérer une question à partir de sa position (ex : /questions?position=2)
@app.route('/questions', methods=['GET'])
def GetQuestionByPosition():
    question = db.get_question_by_position(request.args.get('position', type=int))
    if question is None:
        return 'Not found', 404
    return question.to_json(), 200


# Récupérer une question à partir de son id (ex : /questions/3)
@app.route('/questions/<int:question_id>', methods=['GET'])
def GetQuestionById(question_id):
    question = db.get_question_by_id(question_id)
    if question is None:
        return 'Not found', 404
    return question.to_json(), 200


# Modifier une question existante (réservé à l'admin)
@app.route('/questions/<int:question_id>', methods=['PUT'])
def UpdateQuestion(question_id):
    if not check_auth():
        return 'Unauthorized', 401
    old = db.get_question_by_id(question_id)
    if old is None:
        return 'Not found', 404
    try:
        question = Question.from_json(request.get_json())
    except (KeyError, TypeError, ValueError):
        return 'Bad request', 400
    if not 1 <= question.position <= db.count_questions():
        return 'Bad request', 400
    db.update_question(old, question)
    return '', 204


# Supprimer une question (réservé à l'admin)
@app.route('/questions/<int:question_id>', methods=['DELETE'])
def DeleteQuestion(question_id):
    if not check_auth():
        return 'Unauthorized', 401
    question = db.get_question_by_id(question_id)
    if question is None:
        return 'Not found', 404
    db.delete_question(question)
    return '', 204


# Supprimer toutes les questions (réservé à l'admin)
@app.route('/questions/all', methods=['DELETE'])
def DeleteAllQuestions():
    if not check_auth():
        return 'Unauthorized', 401
    db.delete_all_questions()
    return '', 204


# appelée par l'admin du site après chaque changement (pas par les tests Postman,
# sinon leurs questions remplaceraient celles du quiz)
# Sauvegarde les questions actuelles pour pouvoir les restaurer plus tard
@app.route('/questions/export', methods=['POST'])
def ExportQuestions():
    if not check_auth():
        return 'Unauthorized', 401
    db.save_questions()
    return '', 204


# Enregistrer la participation d'un joueur et calculer son score (route publique, sans token)
@app.route('/participations', methods=['POST'])
def AddParticipation():
    payload = request.get_json()
    player_name = payload.get('playerName') or payload.get('player_name')
    answers = payload.get('answers')
    questions = db.get_all_questions()
    if not player_name or not isinstance(answers, list) or len(answers) != len(questions):
        return 'Bad request', 400
    summaries = []
    for question, answer in zip(questions, answers):
        correct = [r["isCorrect"] for r in question.reponse].index(True) + 1
        summaries.append({"correctAnswerPosition": correct, "wasCorrect": answer == correct})
    score = sum(s["wasCorrect"] for s in summaries)
    db.insert_participation(player_name, score)
    return {"answersSummaries": summaries, "playerName": player_name, "score": score}, 200


# Supprimer toutes les participations (réservé à l'admin)
@app.route('/participations/all', methods=['DELETE'])
def DeleteAllParticipations():
    if not check_auth():
        return 'Unauthorized', 401
    db.delete_all_participations()
    return '', 204


# Recréer la base de données à zéro (réservé à l'admin)
@app.route('/rebuild-db', methods=['POST'])
def RebuildDb():
    if not check_auth():
        return 'Unauthorized', 401
    db.init_db()
    return 'Ok', 200


# Lance le serveur uniquement si on exécute ce fichier directement (python app.py)
if __name__ == "__main__":
    app.run()