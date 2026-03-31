from flask import Blueprint, request, jsonify
from sklearn.linear_model import LinearRegression
import pandas as pd
from models.behavior import BehaviorLog
from models.prediction import Prediction
from models.alert import Alert
from extensions import db

from behavior_logic import (
    calculate_health_score,
    classify_user,
    generate_alerts,
    generate_insights
)

prediction_bp = Blueprint("prediction", __name__)

model = LinearRegression()
model_trained = False  # 🔥 track training


def train_model():
    global model_trained

    logs = BehaviorLog.query.all()

    if len(logs) < 5:
        return False

    df = pd.DataFrame([{
        "sleep": l.sleep_hours,
        "screen": l.screen_time,
        "mood": l.mood_score
    } for l in logs])

    X = df[["sleep", "screen"]]
    y = df["mood"]

    model.fit(X, y)
    model_trained = True
    return True


@prediction_bp.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        # ✅ Validation
        if not data:
            return jsonify({"error": "No input data provided"}), 400

        required_fields = ["sleep", "screen"]
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"{field} is required"}), 400

        sleep = float(data["sleep"])
        screen = float(data["screen"])
        money = float(data.get("money", 0))

        # ✅ Train model if needed
        global model_trained
        if not model_trained:
            trained = train_model()
            if not trained:
                return jsonify({"error": "Not enough data to train model"}), 400

        # ✅ Prediction
        prediction = model.predict([[sleep, screen]])[0]

        # ✅ Analytics
        health_score = calculate_health_score(sleep, screen, money)
        user_type = classify_user(sleep, money, screen)
        alerts = generate_alerts(sleep, screen, money, prediction)
        insights = generate_insights(sleep, screen, money)

        return jsonify({
            "prediction": float(prediction),
            "health_score": health_score,
            "user_type": user_type,
            "alerts": alerts,
            "insights": insights
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500