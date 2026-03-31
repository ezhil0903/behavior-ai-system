from extensions import db
from datetime import datetime


class Prediction(db.Model):
    __tablename__ = "predictions"

    prediction_id = db.Column(db.Integer, primary_key=True)

    # 🔗 User relation
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)

    # 🧠 Input data (VERY IMPORTANT 🔥)
    sleep_hours = db.Column(db.Float, nullable=False)
    screen_time = db.Column(db.Float, nullable=False)
    money_spent = db.Column(db.Float, nullable=False)

    # 🤖 AI output
    predicted_mood = db.Column(db.Float, nullable=False)

    # 📊 Analytics
    health_score = db.Column(db.Integer)
    user_type = db.Column(db.String(50))

    # ⏱️ Timestamp
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # ⚡ Index for fast queries
    __table_args__ = (
        db.Index("idx_prediction_user_time", "user_id", "created_at"),
    )