from flask import Flask, request, jsonify
import pickle
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Load ML model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

# -----------------------
# Fake News Prediction
# -----------------------
@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    text = data["text"]

    vector = vectorizer.transform([text])
    prediction = model.predict(vector)[0]

    prob = model.predict_proba(vector)[0]
    confidence = float(max(prob))

    result = "REAL" if prediction == 1 else "FAKE"

    return jsonify({
        "result": result,
        "confidence": confidence
    })

# -----------------------
# Live News + AI Check
# -----------------------
@app.route("/news", methods=["GET"])
def news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    data = response.json()

    articles = data.get("articles", [])
    news_list = []

    for article in articles[:10]:
        text = (article["title"] or "") + " " + (article["description"] or "")

        vector = vectorizer.transform([text])
        prediction = model.predict(vector)[0]

        prob = model.predict_proba(vector)[0]
        confidence = float(max(prob))

        result = "REAL" if prediction == 1 else "FAKE"

        news_list.append({
            "title": article["title"],
            "description": article["description"],
            "url": article["url"],
            "prediction": result,
            "confidence": confidence
        })

    return jsonify(news_list)

# -----------------------
# Bookmarks (Simple)
# -----------------------
bookmarks = []

@app.route("/bookmark", methods=["POST"])
def bookmark():
    data = request.json
    bookmarks.append(data["title"])
    return jsonify({"message": "Bookmarked"})

@app.route("/bookmarks", methods=["GET"])
def get_bookmarks():
    return jsonify(bookmarks)

if __name__ == "__main__":
    app.run(debug=True)