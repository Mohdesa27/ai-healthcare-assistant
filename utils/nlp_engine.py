from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

# Load Dataset
data = pd.read_csv("data/symptoms.csv")

# TF-IDF
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(data["symptoms"])

# Prediction Function
def predict_disease(user_input):

    user_vector = vectorizer.transform([user_input])

    similarity = cosine_similarity(user_vector, X)

    index = similarity.argmax()

    disease = data.iloc[index]["disease"]

    advice = data.iloc[index]["advice"]

    return disease, advice