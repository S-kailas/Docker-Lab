from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

# Database configuration
db_config = {
    'host': 'mysql',
    'user': 'root',          # Replace with your MySQL username
    'password': 'password1',  # Replace with your MySQL password
    'database': 'company_db' # Replace with your database name
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def index():
    conn = get_db_connection()
    # dictionary=True allows accessing columns by name in HTML (e.g., row.name)
    cursor = conn.cursor(dictionary=True) 
    
    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('index.html', employees=employees)


