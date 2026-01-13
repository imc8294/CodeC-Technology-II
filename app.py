
from flask import Flask, request, jsonify
from flask_bcrypt import Bcrypt
import jwt
import datetime
import psycopg2
from functools import wraps

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'

bcrypt = Bcrypt(app)

# Database connection
conn = psycopg2.connect(
    host="localhost",
    database="auth_db",
    user="postgres",
    password="postgres"
)
cursor = conn.cursor()

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            token = request.headers['Authorization'].split(" ")[1]

        if not token:
            return jsonify({'message': 'Token is missing'}), 401

        try:
            jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
        except:
            return jsonify({'message': 'Token is invalid'}), 401

        return f(*args, **kwargs)
    return decorated

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    hashed_pw = bcrypt.generate_password_hash(data['password']).decode('utf-8')

    cursor.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (data['username'], hashed_pw)
    )
    conn.commit()

    return jsonify({'message': 'User registered successfully'})

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    cursor.execute("SELECT password FROM users WHERE username=%s", (data['username'],))
    user = cursor.fetchone()

    if user and bcrypt.check_password_hash(user[0], data['password']):
        token = jwt.encode({
            'username': data['username'],
            'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
        }, app.config['SECRET_KEY'], algorithm="HS256")

        return jsonify({'token': token})

    return jsonify({'message': 'Invalid credentials'}), 401

@app.route('/dashboard', methods=['GET'])
@token_required
def dashboard():
    return jsonify({'message': 'Welcome to the protected dashboard'})

if __name__ == "__main__":
    app.run(debug=True)
