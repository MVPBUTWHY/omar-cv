"""
Omar Sayed - Personal CV / Portfolio Website
CS50 Final Project

A Flask-powered personal website that presents Omar's education, certificates
and skills, and stores visitor messages sent through the contact form in a
SQLite database. An admin page (protected by a simple password) lets Omar
read the messages he has received.
"""

import sqlite3
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deploying"  # used only to sign the session cookie

DB_PATH = Path(__file__).parent / "cv.db"

# Simple password to view the inbox of messages. Change this before you deploy!
ADMIN_PASSWORD = "omar2026"


# ---------------------------------------------------------------------------
# Database helpers
# ---------------------------------------------------------------------------
def get_db():
    """Open a new database connection with rows returned as dictionaries."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the messages table the first time the app runs."""
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            is_read INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()
    conn.close()


# ---------------------------------------------------------------------------
# Static content (education, certificates, skills)
# In a bigger project this would live in the database instead of in code.
# ---------------------------------------------------------------------------
CERTIFICATES = [
    {
        "title": "Data Management and Analysis",
        "provider": "Huawei ICT Academy",
        "program": "CRA Training Program",
        "date": "2026-01-23",
        "code": "ICTCRA20260123024388",
        "file": "certificates/data-management-and-analysis.jpg",
    },
    {
        "title": "Information Representation and Data Organization",
        "provider": "Huawei ICT Academy",
        "program": "CRA Training Program",
        "date": "2026-01-20",
        "code": "ICTCRA20260120008425",
        "file": "certificates/information-representation.jpg",
    },
    {
        "title": "Cloud Basics: Development and Basic Concepts",
        "provider": "Huawei ICT Academy",
        "program": "CRA Training Program",
        "date": "2026-01-22",
        "code": "ICTCRA20260122010287",
        "file": "certificates/cloud-basics.jpg",
    },
    {
        "title": "Basics of Finance",
        "provider": "HP LIFE",
        "program": "Online Course",
        "date": "2026-07-11",
        "code": "31328377-8658-40b5-9eba-56565fd9e8e6",
        "file": "certificates/basics-of-finance.pdf",
    },
    {
        "title": "Success Mindset",
        "provider": "HP LIFE",
        "program": "Online Course",
        "date": "2026-07-05",
        "code": "27122700-c795-4e72-9bb8-33dc51d1610f",
        "file": "certificates/success-mindset.pdf",
    },
    {
        "title": "Professional Networking for Career Growth",
        "provider": "HP LIFE",
        "program": "Online Course",
        "date": "2026-07-05",
        "code": "0c890269-fbf0-4736-b8a3-5847d692bc93",
        "file": "certificates/professional-networking.pdf",
    },
]
# Show the most recent certificate first
CERTIFICATES.sort(key=lambda c: c["date"], reverse=True)

SKILLS = [
    {"name": "Data Analysis & Organization", "level": "Learning", "category": "Technology"},
    {"name": "Cloud Computing Basics", "level": "Learning", "category": "Technology"},
    {"name": "Spreadsheets (Excel)", "level": "Learning", "category": "Technology"},
    {"name": "Financial Literacy", "level": "Learning", "category": "Business"},
    {"name": "Professional Networking", "level": "Learning", "category": "Business"},
    {"name": "Personal Branding", "level": "Learning", "category": "Business"},
]

SOCIAL_LINKS = {
    "github": "https://github.com/MVPBUTWHY",
    "instagram": "https://www.instagram.com/omarsayed20101",
    "spotify": "https://open.spotify.com/user/31f7kftrq5eo6eqv7g56a6fwgvpm",
    "email": "omarsayed20101@gmail.com",
}


# ---------------------------------------------------------------------------
# Public routes
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return render_template(
        "index.html",
        certificates=CERTIFICATES,
        skills=SKILLS,
        social=SOCIAL_LINKS,
        certificate_count=len(CERTIFICATES),
    )


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    content = request.form.get("message", "").strip()

    if not name or not email or not content:
        flash("Please fill in every field before sending your message.", "error")
        return redirect(url_for("index", _anchor="contact"))

    conn = get_db()
    conn.execute(
        "INSERT INTO messages (name, email, content, created_at) VALUES (?, ?, ?, ?)",
        (name, email, content, datetime.now().strftime("%Y-%m-%d %H:%M")),
    )
    conn.commit()
    conn.close()

    flash("Thanks! Your message has been sent to Omar.", "success")
    return redirect(url_for("index", _anchor="contact"))


# ---------------------------------------------------------------------------
# Simple password-protected inbox, so Omar can read his messages
# ---------------------------------------------------------------------------
@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASSWORD:
            session["is_admin"] = True
        else:
            flash("Wrong password.", "error")
            return redirect(url_for("admin"))

    if not session.get("is_admin"):
        return render_template("admin_login.html")

    conn = get_db()
    messages = conn.execute(
        "SELECT * FROM messages ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return render_template("admin_inbox.html", messages=messages)


@app.route("/admin/logout")
def admin_logout():
    session.pop("is_admin", None)
    return redirect(url_for("admin"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
