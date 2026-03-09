from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import cv2
import numpy as np
import requests

from disease_info import DISEASE_INFO
from crop_guides import CROP_GUIDES
from chatbot_rules import chatbot_response

app = Flask(__name__)
CORS(app)

# Load ML model
model = joblib.load("disease_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")

# ------------------ DISEASE PREDICTION ------------------
@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["image"]
    img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_COLOR)
    img = cv2.resize(img, (128, 128))
    img = img.flatten().reshape(1, -1)

    prediction = model.predict(img)[0]
    confidence = max(model.predict_proba(img)[0])

    disease = label_encoder.inverse_transform([prediction])[0]
    info = DISEASE_INFO.get(disease, DISEASE_INFO["Healthy"])

    return jsonify({
        "crop": crop,
        "disease": disease,
        "confidence": round(float(confidence), 2),
        "symptoms": info["symptoms"],
        "organic_solution": info["organic"],
        "chemical_solution": info["chemical"]
    })

# ------------------ CROP GUIDE ------------------
@app.route("/crop-guide", methods=["GET"])
def crop_guide():
    crop = request.args.get("crop")
    week = int(request.args.get("week"))

    return jsonify(CROP_GUIDES.get(crop, {}).get(week, {}))

# ------------------ WEATHER ------------------
@app.route("/weather", methods=["GET"])
def weather():
    city = request.args.get("city", "Hyderabad")
    API_KEY = "YOUR_OPENWEATHER_API_KEY"

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    data = requests.get(url).json()

    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]

    alerts = []
    if humidity > 80:
        alerts.append("High humidity – fungal disease risk")
    if temp > 35:
        alerts.append("High temperature – heat stress warning")

    return jsonify({
        "temperature": temp,
        "humidity": humidity,
        "alerts": alerts
    })

# ------------------ CHATBOT ------------------
@app.route("/chat", methods=["POST"])
def chat():
    query = request.json["message"]
    reply = chatbot_response(query)
    return jsonify({"reply": reply})

# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True)