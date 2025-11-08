# یک اپلیکیشن ساده Flask
from flask import Flask, jsonify, request, render_template_string
import os
import psycopg2

app = Flask(__name__)

# اطلاعات اتصال به دیتابیس از متغیرهای محیطی
DB_HOST = os.environ.get('DB_HOST', 'db') # نام سرویس دیتابیس در docker-compose
DB_NAME = os.environ.get('DB_NAME', 'mydatabase')
DB_USER = os.environ.get('DB_USER', 'myuser')
DB_PASS = os.environ.get('DB_PASS', 'mypassword')
STUDENT_ID = "4001262046" # شناسه دانشجو برای روت

def get_db_connection():
    # تلاش برای اتصال به دیتابیس
    try:
        conn = psycopg2.connect(host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS)
        return conn
    except Exception as e:
        return str(e)

HTML_TEMPLATE = """
<!doctype html>
<title>{{ title }}</title>
<h1>{{ message }}</h1>
<p>Database Status: {{ db_status }}</p>
"""

@app.route('/')
def index():
    conn_status = get_db_connection()
    db_status = "Connection Successful!" if isinstance(conn_status, psycopg2.extensions.connection) else f"Connection Error: {conn_status}"
    return render_template_string(HTML_TEMPLATE, title="Home Page", message="Welcome to the main page!", db_status=db_status)

@app.route('/home')
def home():
    conn_status = get_db_connection()
    db_status = "Connection Successful!" if isinstance(conn_status, psycopg2.extensions.connection) else f"Connection Error: {conn_status}"
    return render_template_string(HTML_TEMPLATE, title="Home Page", message="This is the Home Page.", db_status=db_status)


@app.route('/about')
def about():
    conn_status = get_db_connection()
    db_status = "Connection Successful!" if isinstance(conn_status, psycopg2.extensions.connection) else f"Connection Error: {conn_status}"
    return render_template_string(HTML_TEMPLATE, title="About Page", message="This application is containerized with Docker.", db_status=db_status)

@app.route(f'/{STUDENT_ID}')
def student_id_route():
    conn_status = get_db_connection()
    db_status = "Connection Successful!" if isinstance(conn_status, psycopg2.extensions.connection) else f"Connection Error: {conn_status}"
    return render_template_string(HTML_TEMPLATE, title="Student ID Route", message=f"Student ID: {STUDENT_ID}", db_status=db_status)

if __name__ == '__main__':
    # در محیط داکر، پورت 8080 را bind میکنیم
    app.run(debug=True, host='0.0.0.0', port=8080)