from extensions import db
from datetime import datetime


class Alert(db.Model):
    __tablename__ = "alerts"

    alert_id = db.Column(db.Integer, primary_key=True)

    # 🔗 User relation
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)

    # 📝 Alert message
    message = db.Column(db.Text, nullable=False)

    # 📂 Type (sleep, screen, spending, mood)
    alert_type = db.Column(db.String(50))

    # ⚠️ Severity (low, medium, high)
    severity = db.Column(db.String(20))

    # 👁️ Read / Unread
    is_read = db.Column(db.Boolean, default=False)

    # ⏱️ Time created
    created_at = db.Column(db.DateTime, default=datetime.utcnow)