import os
#course-app service app which manages course
from flask import Flask, request, jsonify
import mysql.connector
app = Flask(__name__)
def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "mysql_db"),
        user=os.environ.get("DB_USER", "appuser"),
        password=os.environ.get("DB_PASSWORD", "redhat"),
        database=os.environ.get("DB_NAME", "schooldb")
    )
@app.route('/courses', methods=['GET', 'POST'])
def courses():
    if request.method == 'POST':
        data = request.get_json()
        title = data.get('title')
        if title:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO courses (title) VALUES (%s)", (title,))
            conn.commit()
            cursor.close()
            conn.close()
            return jsonify({"message": "Course added"}), 201
        return jsonify({"error": "Invalid input"}), 400
    else:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM courses")
        courses = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(courses)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)        