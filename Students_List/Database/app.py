from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="preethi@03",
    database="school"
)

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Add Student
@app.route('/add', methods=['POST'])
def add_student():
    name = request.form['name']

    cursor = db.cursor()
    cursor.execute("INSERT INTO students (name) VALUES (%s)", (name,))
    db.commit()

    return redirect('/students')

# Delete Student (FIXED)
@app.route('/delete/<int:id>', methods=['POST'])
def delete_student(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM students WHERE id = %s", (id,))
    db.commit()

    return redirect('/students')

# View Students
@app.route('/students')
def students():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM students")
    details = cursor.fetchall()

    return render_template('student.html', students=details)

if __name__ == "__main__":
    app.run(debug=True)