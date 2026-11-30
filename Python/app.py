from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session
import json

app = Flask(__name__)
app.secret_key = "quiz_secret_key"

# Load questions
with open("questions.json", "r") as file:
    all_questions = json.load(file)


# Homepage
# Friend's Landing Page
@app.route("/")
def home():
    return render_template("landing.html")
# Login Page
@app.route("/login")
def login():
    return render_template("login.html")
# Leaderboard Page
@app.route("/leaderboard")
def leaderboard():
    return render_template("leaderboard.html")

# Your Subject Selection Page
@app.route("/subjects")
def subjects():
    return render_template("index.html")


# Select subject and start quiz
@app.route("/start/<subject>")
def start(subject):

    subjects = ["Python", "DSA", "Mathematics", "Web Development"]

    if subject not in subjects:
        return redirect(url_for("home"))

    selected_questions = [
        q for q in all_questions
        if q["subject"] == subject
    ]

    session["quiz_questions"] = selected_questions
    session["answers"] = {}
    session["subject"] = subject

    return redirect(url_for("quiz", q_no=1))


# Quiz page
@app.route("/quiz/<int:q_no>", methods=["GET", "POST"])
def quiz(q_no):

    questions = session.get("quiz_questions", [])

    if not questions:
        return redirect(url_for("home"))

    total = len(questions)

    if q_no < 1 or q_no > total:
        return redirect(url_for("home"))

    if request.method == "POST":

        answer = request.form.get("answer")
        answers = session.get("answers", {})

        if answer:
            answers[str(q_no)] = answer

        session["answers"] = answers

        if request.form.get("action") == "finish" or q_no == total:
            return redirect(url_for("result"))

        return redirect(url_for("quiz", q_no=q_no + 1))

    question = questions[q_no - 1]

    return render_template(
        "quiz.html",
        question=question,
        q_no=q_no,
        total=total
    )


# Result page
@app.route("/result")
def result():

    questions = session.get("quiz_questions", [])
    answers = session.get("answers", {})

    if not questions:
        return redirect(url_for("home"))

    total = len(questions)

    correct = 0
    wrong = 0
    unanswered = 0

    for i, question in enumerate(questions):

        user_answer = answers.get(str(i + 1))

        if not user_answer:
            unanswered += 1

        elif user_answer == question["answer"]:
            correct += 1

        else:
            wrong += 1

    percentage = (correct / total) * 100

    subject = session.get("subject", "Python")

    if percentage >= 80:
        insight = "Excellent performance! Keep practising to maintain your progress."

    elif percentage >= 60:
        insight = "Good job! Review a few topics to improve your score."

    else:
        insight = "Keep practising! Revising the concepts will help you improve."

    result_data = {
        "student_name": "Student",
        "quiz_title": subject + " Quiz",
        "completed_at": datetime.now().strftime("%d %B %Y, %I:%M %p"),
        "percentage": percentage,
        "correct": correct,
        "wrong": wrong,
        "unanswered": unanswered,
        "total": total,
        "insight": insight,
        "subject_names": [subject],
        "subject_scores": [percentage]
    }

    return render_template(
        "result.html",
        result=result_data
    )


if __name__ == "__main__":
    app.run(debug=True)