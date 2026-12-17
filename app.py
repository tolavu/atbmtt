from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

def load_questions():
    json_path = os.path.join(os.path.dirname(__file__), "questions.json")
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"Không tìm thấy file {json_path}. Hãy đặt questions.json cùng thư mục với app.py.")
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/questions")
def get_questions():
    return jsonify(load_questions())

if __name__ == "__main__":
    app.run(debug=True, port=5000)
