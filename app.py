import os

from flask import Flask
from flask_cors import CORS   # 🔥 ADD THIS
from config import Config
from extensions import db, jwt

from routes.auth_routes import auth_bp
from routes.behavior_routes import behavior_bp
from routes.prediction_routes import prediction_bp

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)   # 🔥 ADD THIS LINE (VERY IMPORTANT)

db.init_app(app)
jwt.init_app(app)

app.register_blueprint(auth_bp)
app.register_blueprint(behavior_bp)
app.register_blueprint(prediction_bp)

@app.route("/")
def home():
    return "Backend Running 🚀"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)