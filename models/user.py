from extensions import db
from datetime import datetime


class User(db.Model):
    __tablename__ = "users"

    user_id = db.Column(db.Integer, primary_key=True)

    # 👤 Basic Info
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    # ⏱️ Timestamp
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # 🔗 Relationships (VERY IMPORTANT 🔥)
    behaviors = db.relationship("BehaviorLog", backref="user", lazy=True)
    predictions = db.relationship("Prediction", backref="user", lazy=True)
    alerts = db.relationship("Alert", backref="user", lazy=True)

    # ⚡ Index for faster login queries
    __table_args__ = (
        db.Index("idx_user_email", "email"),
    )