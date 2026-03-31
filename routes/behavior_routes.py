from flask import Blueprint, request, jsonify
from extensions import db
from models.behavior import BehaviorLog
from datetime import datetime

behavior_bp = Blueprint("behavior", __name__)


@behavior_bp.route("/add-log", methods=["POST"])
def add_log():
    try:
        data = request.json

        # ✅ Validation
        required_fields = ["user_id", "sleep", "screen", "work", "mood", "money"]
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"{field} is required"}), 400

        # ✅ Create log
        log = BehaviorLog(
            user_id=int(data["user_id"]),
            sleep_hours=float(data["sleep"]),
            screen_time=float(data["screen"]),
            work_hours=float(data["work"]),
            mood_score=float(data["mood"]),
            money_spent=float(data["money"]),
            created_at=datetime.utcnow()  # 🔥 important for analytics
        )

        db.session.add(log)
        db.session.commit()

        # ✅ Response (return saved data)
        return jsonify({
            "message": "Log added successfully",
            "data": {
                "user_id": log.user_id,
                "sleep": log.sleep_hours,
                "screen": log.screen_time,
                "work": log.work_hours,
                "mood": log.mood_score,
                "money": log.money_spent,
                "created_at": log.created_at
            }
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500