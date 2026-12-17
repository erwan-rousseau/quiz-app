from flask import Flask
from flask_cors import CORS
from flask import Flask, request
import hashlib
import jwt_utils

app = Flask(__name__)
CORS(app)
@app.route('/')
def hello_world():
	x = 'world'
	return f"Hello, {x}"

@app.route('/quiz-info', methods=['GET'])
def GetQuizInfo():
	return {"size": 0, "scores": []}, 200

@app.route('/login',methods = ['POST'])
def PostLogin():
	payload = request.get_json()
	tried_password=payload['password'].encode('UTF-8')
	hashed= hashlib.md5(tried_password).digest()
	if hashed==b'\t\x8fk\xcdF!\xd3s\xca\xdeN\x83&\'\xb4\xf6':
		return{"token":jwt_utils.build_token()},200 
	else:
		return 'Unauthorized', 401

@app.route('/questions',methods=['POST'])
def AddQuestion():
	request.headers.get('Authorization')
	request.get_json()
	


if __name__ == "__main__":
    app.run()


