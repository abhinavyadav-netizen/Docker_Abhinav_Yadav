import json
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from pymongo import MongoClient

# Read MONGO_URI and DB_NAME from the .env file (passed by docker compose)
load_dotenv()

app = Flask(__name__)
app.json.sort_keys = False

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "flask_assignment")


def get_collection():
    """Connect to MongoDB Atlas and return the 'submissions' collection."""
    if not MONGO_URI:
        raise RuntimeError("MONGO_URI is not set")
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    return client[DB_NAME]["submissions"]


@app.route("/api")
def api():
    # Read the list from data.json and send it as JSON
    with open(DATA_FILE, "r") as file:
        data = json.load(file)
    return jsonify(data)


@app.route("/submit", methods=["POST"])
def submit():
    # The Express frontend sends the form fields: name and email
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()

    if not name or not email:
        return jsonify({"status": "error", "message": "Name and email are required."}), 400

    try:
        get_collection().insert_one({"name": name, "email": email})
    except Exception as e:
        return jsonify({"status": "error", "message": f"Database error: {e}"}), 500

    return jsonify({"status": "success", "message": "Data submitted successfully"}), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
