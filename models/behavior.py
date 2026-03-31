from extensions import db
from datetime import datetime


class BehaviorLog(db.Model):
    __tablename__ = "daily_behavior_logs"

    log_id = db.Column(db.Integer, primary_key=True)

    # 🔗 User relation
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)

    # 🧠 Behavior data
    sleep_hours = db.Column(db.Float, nullable=False)
    screen_time = db.Column(db.Float, nullable=False)
    work_hours = db.Column(db.Float, nullable=False)
    mood_score = db.Column(db.Integer, nullable=False)
    money_spent = db.Column(db.Float, nullable=False)

    # ⏱️ Timestamp (VERY IMPORTANT 🔥)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # ⚡ Optional index for faster queries
    __table_args__ = (
        db.Index("idx_user_time", "user_id", "created_at"),
    )