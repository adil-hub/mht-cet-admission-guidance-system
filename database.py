import sqlite3

DB = "predictor.db"

def save_student(
    name,
    percentile,
    category,
    gender,
    branch):

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO students(
        name,
        percentile,
        category,
        gender,
        branch)
        VALUES(?,?,?,?,?)
        """,
        (
            name,
            percentile,
            category,
            gender,
            branch
        )
    )

    conn.commit()
    conn.close()