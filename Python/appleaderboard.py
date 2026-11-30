from flask import Flask, render_template
from leaderboard import get_leaderboard, get_top_three

app = Flask(__name__)

@app.route("/")
def home():

    students = get_leaderboard()
    top_three = get_top_three()

    return render_template(
        "leaderboard.html",
        students=students,
        top_three=top_three
    )

if __name__ == "__main__":
    app.run(debug=True)