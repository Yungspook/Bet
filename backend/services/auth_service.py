from flask import session
from werkzeug.security import check_password_hash, generate_password_hash

from backend.services.db import get_connection


def current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None

    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, email, name, created_at FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()
    return dict(row) if row else None


def register_user(name: str, email: str, password: str):
    name = (name or "").strip()
    email = (email or "").strip().lower()
    password = password or ""

    if len(name) < 2:
        return None, "Name must be at least 2 characters."
    if "@" not in email:
        return None, "Enter a valid email address."
    if len(password) < 8:
        return None, "Password must be at least 8 characters."

    try:
        with get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                (name, email, generate_password_hash(password)),
            )
            user_id = cursor.lastrowid
    except Exception:
        return None, "An account with that email already exists."

    session["user_id"] = user_id
    return current_user(), None


def login_user(email: str, password: str):
    email = (email or "").strip().lower()
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()

    if not row or not check_password_hash(row["password_hash"], password or ""):
        return None, "Invalid email or password."

    session["user_id"] = row["id"]
    return current_user(), None


def logout_user():
    session.pop("user_id", None)
