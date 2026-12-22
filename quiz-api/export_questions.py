# Copie les questions de la base dans questions.json.
# L'admin du site le fait déjà tout seul ; à lancer si la base a été modifiée autrement.
import db

print(f"{db.save_questions()} questions copiées dans questions.json")
