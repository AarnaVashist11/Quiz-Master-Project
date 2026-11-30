import sqlite3

def create_database():
    conn = sqlite3.connect("leaderboard.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            total_questions INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_result(student_name, score, total_questions):
    conn = sqlite3.connect("leaderboard.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO quiz_results
        (student_name, score, total_questions)
        VALUES (?, ?, ?)
    """, (student_name, score, total_questions))

    conn.commit()
    conn.close()


def get_results():
    conn = sqlite3.connect("leaderboard.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT student_name, score, total_questions
        FROM quiz_results
    """)

    results = cursor.fetchall()
    conn.close()

    return results


if __name__ == "__main__":
    create_database()
    print("Leaderboard database created successfully!")