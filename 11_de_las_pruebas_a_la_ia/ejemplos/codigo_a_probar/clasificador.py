import csv
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

def lee_mensajes(fichero):
    with open(fichero, encoding="utf-8") as f:
        return list(csv.DictReader(f))

def entrena(mensajes):
    """Crea un clasificador a partir de mensajes ya clasificados."""
    modelo = make_pipeline(CountVectorizer(), MultinomialNB())
    return modelo.fit([m["mensaje"] for m in mensajes], [m["clase"] for m in mensajes])
