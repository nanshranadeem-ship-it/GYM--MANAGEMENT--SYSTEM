from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_PATH = Path(__file__).with_name("gym.db")

MEMBERSHIP_PLANS = [
    {"name": "Basic", "price": "Rs. 3,000 / month", "features": ["Gym access", "Locker facility", "Basic equipment"]},
    {"name": "Standard", "price": "Rs. 5,000 / month", "features": ["All Basic features", "Group fitness classes", "Fitness assessment"]},
    {"name": "Premium", "price": "Rs. 8,000 / month", "features": ["All Standard features", "Personal training session", "Priority support"]},
]

def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL
        )""")

@app.route("/")
def home():
    highlights = [
        {"title": "Modern Equipment", "description": "Train with a range of modern gym equipment."},
        {"title": "Expert Trainers", "description": "Get guidance from our supportive fitness team."},
        {"title": "Flexible Plans", "description": "Choose a membership plan that suits your goals."},
    ]
    return render_template("index.html", highlights=highlights)

@app.route("/about")
def about():
    facilities = ["Cardio machines", "Strength training area", "Free weights", "Changing rooms", "Group workout space"]
    team = [
        {"name": "Fitness Coaching Team", "role": "Training guidance"},
        {"name": "Member Support Team", "role": "Membership assistance"},
    ]
    return render_template("about.html", facilities=facilities, team=team)

@app.route("/membership")
def membership():
    return render_template("membership.html", plans=MEMBERSHIP_PLANS)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if not all([name, email, message]):
            flash("Please complete every field.", "error")
        else:
            with get_db() as db:
                db.execute("INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
                           (name, email, message))
            flash("Thank you! Your message has been received.", "success")
            return redirect(url_for("contact"))
    return render_template("contact.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or not password:
            flash("Please complete every field.", "error")
        elif len(password) < 6:
            flash("Password must contain at least 6 characters.", "error")
        else:
            try:
                with get_db() as db:
                    db.execute("INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                               (name, email, generate_password_hash(password)))
                flash("Registration successful. You can now log in.", "success")
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                flash("This email is already registered.", "error")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with get_db() as db:
            user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session["user_name"] = user["name"]
            flash(f"Welcome, {user['name']}!", "success")
            return redirect(url_for("home"))
        flash("Invalid email or password.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user_name", None)
    flash("You have logged out.", "success")
    return redirect(url_for("home"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
