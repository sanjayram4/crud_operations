from flask import Flask, render_template, request, redirect
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

#Execution code
cursor = db.cursor(dictionary=True)

# Home page (Read)
@app.route('/')
def index():
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return render_template('index.html', users=users)

# Create
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    email = request.form['email']

    sql = "INSERT INTO users (name, email) VALUES (%s, %s)"
    cursor.execute(sql, (name, email))
    db.commit()

    return redirect('/')

# Delete
@app.route('/delete/<int:id>')
def delete(id):
    cursor.execute("DELETE FROM users WHERE id=%s", (id,))
    db.commit()
    return redirect('/')

# Edit page
@app.route('/edit/<int:id>')
def edit(id):
    cursor.execute("SELECT * FROM users WHERE id=%s", (id,))
    user = cursor.fetchone()
    return render_template('edit.html', user=user)

# Update
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    email = request.form['email']

    sql = "UPDATE users SET name=%s, email=%s WHERE id=%s"
    cursor.execute(sql, (name, email, id))
    db.commit()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
