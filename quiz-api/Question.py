class Question:
    def __init__(self, title: str, text: str, image: str, position: int, reponse: list, comment: str = ""):
        self.title = title
        self.text = text
        self.image = image
        self.position = position
        self.reponse = reponse
        self.comment = comment

    def setId(self,id:int):
        self.id= id

    def setTitle(self,title:str):
        self.title = title

    def setImage(self,image: str):
        self.image = image


    def setPosition(self,position: int ):
        self.position = position
    
    def setReponse(self, reponse:list):
        self.reponse = reponse

    def getId(self):
            return self.id
    
    def getTitle(self):
            return self.title
    
    def getImage(self):
            return self.image
    
    
    def getPosition(self):
            return self.position
    
    def getReponse(self):
            return self.reponse

    @staticmethod
    def from_json(data: dict):
        # une seule bonne réponse par question
        if sum(1 for r in data["possibleAnswers"] if r["isCorrect"]) != 1:
            raise ValueError("Il faut exactement une bonne réponse")
        return Question(
            data["title"],
            data["text"],
            data.get("image", ""),
            int(data["position"]),
            data["possibleAnswers"],
            data.get("comment") or "",
        )

    def to_json(self):
        return {
            "id": self.id,
            "title": self.title,
            "text": self.text,
            "image": self.image,
            "position": self.position,
            "possibleAnswers": self.reponse,
            "comment": self.comment,
        }
