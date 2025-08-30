from flask import Flask, render_template, request, redirect, make_response
import sqlite3
import datetime

app = Flask(__name__)
app.secret_key = 'simulacion_academica'

# Crear base de datos si no existe
def init_db():
    with sqlite3.connect('database.db') as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS registros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT,
                password TEXT,
                user_agent TEXT,
                ip TEXT,
                timestamp TEXT,
                cookie TEXT,
                lat REAL,
                lon REAL
            )
        ''')
        conn.commit()

init_db()

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user_agent = request.headers.get('User-Agent')
        ip = request.remote_addr or '127.0.0.1'
        timestamp = datetime.datetime.now().isoformat()
        cookie = request.cookies.get('demo_cookie', 'not set')

        # Coordenadas opcionales desde POST (si el usuario las acepta)
        lat = request.form.get('lat')
        lon = request.form.get('lon')
        lat = float(lat) if lat else None
        lon = float(lon) if lon else None

        with sqlite3.connect('database.db') as conn:
            c = conn.cursor()
            c.execute('''
                INSERT INTO registros (email, password, user_agent, ip, timestamp, cookie, lat, lon)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (email, password, user_agent, ip, timestamp, cookie, lat, lon))
            conn.commit()

        return redirect('/dashboard')

    response = make_response(render_template('login.html'))  # este es el HTML combinado
    response.set_cookie('demo_cookie', 'simulacion_cookie')
    return response

@app.route('/dashboard')
def dashboard():
    with sqlite3.connect('database.db') as conn:
        c = conn.cursor()
        c.execute('SELECT * FROM registros ORDER BY timestamp DESC')
        registros = c.fetchall()
    return render_template('dashboard.html', registros=registros)

if __name__ == '__main__':
    app.run(debug=True)
