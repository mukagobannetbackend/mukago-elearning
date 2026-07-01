#!/bin/bash

# Setup Python environment
echo "Setting up Python environment..."
pip install -r requirements.txt

# Initialize Databases
echo "Initializing multi-database structure..."
python3 -c "from app import db; db.create_all()"

# Start Server
echo "Starting Mukago API..."
gunicorn -w 4 -b 0.0.0.0:5000 app:app
