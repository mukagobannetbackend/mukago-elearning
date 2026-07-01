import os
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Multi-Database Configuration (using binds)
# 1. Users DB, 2. Academic DB, 3. Content DB, 4. Analytics DB, 5. Communication DB
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('USERS_DB_URL', 'sqlite:///users.db')
app.config['SQLALCHEMY_BINDS'] = {
    'academic': os.getenv('ACADEMIC_DB_URL', 'sqlite:///academic.db'),
    'content': os.getenv('CONTENT_DB_URL', 'sqlite:///content.db'),
    'analytics': os.getenv('ANALYTICS_DB_URL', 'sqlite:///analytics.db'),
    'communication': os.getenv('COMMUNICATION_DB_URL', 'sqlite:///communication.db')
}
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Basic Route
@app.route('/')
def home():
    return jsonify({"message": "Mukago ELearning Platform API", "status": "online"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
