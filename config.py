import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "change-me"
    )

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///cricket.db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    ADMIN_USERNAME = os.getenv(
        "ADMIN_USERNAME",
        "BSW"
    )

    ADMIN_PASSWORD = os.getenv(
        "ADMIN_PASSWORD",
        "Willows@0963"
    )

    MAX_PLAYERS = int(
        os.getenv(
            "MAX_PLAYERS",
            12
        )
    )

    REGISTRATION_CLOSE_HOURS = int(
        os.getenv(
            "REGISTRATION_CLOSE_HOURS",
            12
        )
    )