import hmac
import logging
import os
import random
from datetime import timedelta

from flask import Flask, flash, redirect, render_template, request, session, url_for
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from quiz_data import quiz

LABELS = ["A", "B", "C", "D"]

app = Flask(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")

SECRET_KEY = os.environ.get("SECRET_KEY")
if not SECRET_KEY:
    app.logger.warning("SECRET_KEY not set: using a random key, sessions reset on restart.")
    SECRET_KEY = os.urandom(32)
APP_PASSWORD = os.environ.get("APP_PASSWORD", "")
if not APP_PASSWORD:
    app.logger.warning("APP_PASSWORD not set: the quiz is open to anyone.")

app.config.update(
    SECRET_KEY=SECRET_KEY,
    PERMANENT_SESSION_LIFETIME=timedelta(days=7),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("RENDER") == "true",
)

limiter = Limiter(get_remote_address, app=app, storage_uri="memory://")


@app.before_request
def require_login():
    session.permanent = True
    if not APP_PASSWORD or session.get("authenticated"):
        return None
    if request.endpoint in ("login", "static"):
        return None
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
@limiter.limit("10 per minute", methods=["POST"])
def login():
    if not APP_PASSWORD:
        return redirect(url_for("question"))
    if request.method == "POST":
        password = request.form.get("password", "")
        if hmac.compare_digest(password.encode(), APP_PASSWORD.encode()):
            session["authenticated"] = True
            return redirect(url_for("question"))
        flash("Wrong password.")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


def start_quiz():
    session["order"] = random.sample(range(len(quiz)), len(quiz))
    session["pos"] = 0
    session["correct"] = 0
    session.pop("perm", None)


def current_question():
    """Return (original index, question) at the current position, or None if finished."""
    if "order" not in session:
        start_quiz()
    pos = session["pos"]
    if pos >= len(session["order"]):
        return None
    idx = session["order"][pos]
    return idx, quiz[idx]


@app.route("/")
def home():
    return redirect(url_for("question"))


@app.route("/restart")
def restart():
    start_quiz()
    return redirect(url_for("question"))


@app.route("/question")
def question():
    current = current_question()
    if current is None:
        return redirect(url_for("finish"))
    idx, q = current
    # Shuffle the options once per question; keep the order stable on reload.
    perm = session.get("perm")
    if not perm or perm[0] != session["pos"]:
        keys = list(q["options"])
        random.shuffle(keys)
        perm = [session["pos"], keys]
        session["perm"] = perm
    options = [(LABELS[i], q["options"][key]) for i, key in enumerate(perm[1])]
    return render_template(
        "quiz.html",
        q=q,
        ref=idx + 1,
        options=options,
        pos=session["pos"],
        number=session["pos"] + 1,
        total=len(session["order"]),
        correct=session["correct"],
    )


@app.route("/submit", methods=["POST"])
def submit():
    current = current_question()
    if current is None:
        return redirect(url_for("finish"))
    # Ignore stale or repeated submissions (back button, refresh).
    if request.form.get("pos") != str(session["pos"]) or "perm" not in session:
        return redirect(url_for("question"))
    idx, q = current
    keys = session["perm"][1]
    label = request.form.get("answer")
    if label not in LABELS[: len(keys)]:
        flash("Please select an answer.")
        return redirect(url_for("question"))

    chosen_key = keys[LABELS.index(label)]
    is_correct = chosen_key == q["answer"]
    correct_label = LABELS[keys.index(q["answer"])]

    session["correct"] += int(is_correct)
    session["pos"] += 1
    session.pop("perm", None)

    return render_template(
        "result.html",
        q=q,
        is_correct=is_correct,
        user_label=label,
        user_text=q["options"][chosen_key],
        correct_label=correct_label,
        correct_text=q["options"][q["answer"]],
        is_last=session["pos"] >= len(session["order"]),
        correct=session["correct"],
        answered=session["pos"],
    )


@app.route("/finish")
def finish():
    if "order" not in session:
        return redirect(url_for("question"))
    answered = session["pos"]
    correct = session["correct"]
    percentage = round(correct / answered * 100) if answered else 0
    return render_template("finish.html", answered=answered, correct=correct, percentage=percentage)


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
