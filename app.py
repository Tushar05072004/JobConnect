
from flask import Flask, request, redirect, url_for, render_template_string
from pathlib import Path
import mysql.connector
import os

app = Flask(__name__)

HTML_FILE = Path(__file__).parent / "templates" / "index.html"


# Connect Python to MySQL
def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME"),
        port=3306
    )


# Insert sample jobs if the table is empty
def initialize_jobs():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM jobs")
    count = cursor.fetchone()[0]

    if count == 0:
        sample_jobs = [
            ("Python Developer", "TechNova", "Pune", "Full-time"),
            ("Data Analyst", "InsightWorks", "Mumbai", "Internship"),
            ("Web Developer", "BrightApps", "Remote", "Full-time")
        ]

        cursor.executemany(
            """INSERT INTO jobs
            (title, company, location, job_type)
            VALUES (%s, %s, %s, %s)""",
            sample_jobs
        )
        conn.commit()

    cursor.close()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def home():

    # Add a new job
    if request.method == "POST":

        title = request.form.get("title", "").strip()
        company = request.form.get("company", "").strip()
        location = request.form.get("location", "").strip()
        job_type = request.form.get("job_type", "Full-time").strip()

        if title and company and location:

            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute(
                """INSERT INTO jobs
                (title, company, location, job_type)
                VALUES (%s, %s, %s, %s)""",
                (title, company, location, job_type)
            )

            conn.commit()
            cursor.close()
            conn.close()

        return redirect(url_for("home"))

    # Search jobs from MySQL
    keyword = request.args.get("q", "").strip()

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    search = f"%{keyword}%"

    cursor.execute(
        """SELECT id, title, company, location,
        job_type AS type
        FROM jobs
        WHERE title LIKE %s
        OR company LIKE %s
        OR location LIKE %s
        OR job_type LIKE %s
        ORDER BY id DESC""",
        (search, search, search, search)
    )

    filtered_jobs = cursor.fetchall()

    cursor.close()
    conn.close()

    html = HTML_FILE.read_text(encoding="utf-8")

    return render_template_string(
        html,
        jobs=filtered_jobs,
        keyword=keyword
    )


if __name__ == "__main__":
    initialize_jobs()
    app.run(host="0.0.0.0", port=5000, debug=False)

