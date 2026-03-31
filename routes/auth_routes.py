from flask import Blueprint, request, jsonify
from extensions import db
from models.user import User
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    try:
        data = request.json

        # ✅ Validation
        required_fields = ["name", "email", "password"]
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"{field} is required"}), 400

        # ✅ Check if user already exists
        existing_user = User.query.filter_by(email=data["email"]).first()
        if existing_user:
            return jsonify({"error": "Email already registered"}), 400

        # ✅ Hash password (VERY IMPORTANT 🔥)
        hashed_password = generate_password_hash(data["password"])

        user = User(
            name=data["name"],
            email=data["email"],
            password_hash=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        return jsonify({"message": "User registered successfully"}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


@auth_bp.route("/login", methods=["POST"])
def login():
    try:
        data = request.json

        # ✅ Validation
        if "email" not in data or "password" not in data:
            return jsonify({"error": "Email and password required"}), 400

        user = User.query.filter_by(email=data["email"]).first()

        if not user:
            return jsonify({"error": "User not found"}), 401

        # ✅ Check password
        if not check_password_hash(user.password_hash, data["password"]):
            return jsonify({"error": "Invalid password"}), 401

        # ✅ Generate JWT
        token = create_access_token(identity=user.user_id)

        return jsonify({
            "message": "Login successful",
            "token": token,
            "user": {
                "id": user.user_id,
                "name": user.name,
                "email": user.email
            }
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500