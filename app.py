from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import pandas as pd
from datetime import datetime

app = Flask(__name__)
CORS(app)

with open("models/random_forest_model.pkl", "rb") as file:
    model = pickle.load(file)

@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.json

        url = data.pop("url", "Unknown")

        df = pd.DataFrame([data])

        prediction = model.predict(df)[0]

        probability = model.predict_proba(df)[0]

        confidence = round(max(probability) * 100, 2)

        return jsonify({
            "prediction": int(prediction),
            "confidence": confidence,
            "url": url,
            "checked_at": datetime.now().strftime("%H:%M")
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(port=5000)