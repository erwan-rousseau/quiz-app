FROM python:3.13-alpine
WORKDIR /app

# les dépendances d'abord : Docker les garde en cache tant que ce fichier ne change pas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# gunicorn : serveur de production (celui de Flask est réservé au développement)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
