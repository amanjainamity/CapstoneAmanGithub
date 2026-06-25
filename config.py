import os
import secrets
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Centralised application configuration loaded from environment variables."""

    SECRET_KEY: str = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)

    DEBUG: bool = os.environ.get("DEBUG", "False").lower() in ("1", "true", "yes")

    DATABASE_PATH: str = os.environ.get(
        "DATABASE_PATH", os.path.join("instance", "students.db")
    )

    LOG_PATH: str = os.environ.get(
        "LOG_PATH", os.path.join("instance", "logs", "app.log")
    )

    COURSES: list = [
        c.strip()
        for c in os.environ.get(
            "COURSES",
            "Computer Science,Information Technology,Business Administration,"
            "Mechanical Engineering,Electrical Engineering,Civil Engineering,"
            "Mathematics,Physics,Chemistry,Biology",
        ).split(",")
        if c.strip()
    ]
