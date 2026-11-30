import sqlite3

def get_leaderboard():

    conn = sqlite3.connect("leaderboard.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT student_name, score, total_questions
        FROM quiz_results
    """)

    students = cursor.fetchall()

    conn.close()

    leaderboard = []

    for student in students:

        name = student[0]
        score = student[1]
        total = student[2]

        percentage = (score / total) * 100

        leaderboard.append({
            "name": name,
            "score": score,
            "total": total,
            "percentage": round(percentage, 2)
        })

    leaderboard.sort(
        key=lambda x: x["percentage"],
        reverse=True
    )

    for rank, student in enumerate(leaderboard, start=1):
        student["rank"] = rank

    return leaderboard


def get_top_three():

    leaderboard = get_leaderboard()

    return leaderboard[:3]