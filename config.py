class Config:
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:ezhil1509@localhost/behavior_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = "super-secret-key"