from flask import Flask, request, jsonify
import os
import json

app = Flask(__name__)

DATA_FILE = "data.json"


# Ensure data file exists
def init_data_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({}, f)


# Load data
def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


# Save data
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# Home route
@app.route("/")
def home():
    return "Server is running ✅"


# Add data
@app.route("/add", methods=["POST"])
def add_data():
    content = request.json

    if not content or "key" not in content or "value" not in content:
        return jsonify({"error": "Invalid input"}), 400

    data = load_data()
    data[content["key"]] = content["value"]
    save_data(data)

    return jsonify({"message": "Data saved"})


# Get data
@app.route("/get/<key>")
def get_data(key):
    data = load_data()

    if key in data:
        return jsonify({key: data[key]})
    else:
        return jsonify({"error": "Key not found"}), 404


# Delete data
@app.route("/delete/<key>", methods=["DELETE"])
def delete_data(key):
    data = load_data()

    if key in data:
        del data[key]
        save_data(data)
        return jsonify({"message": "Deleted"})
    else:
        return jsonify({"error": "Key not found"}), 404


# Run server
if __name__ == "__main__":
    init_data_file()
    app.run(host="0.0.0.0", port=8000)