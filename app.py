from flask import Flask, render_template, jsonify, request
import json
import os

app = Flask(__name__)

SUBJECT_FILES = {
    "atbm": "questions.json",
    "qtrrtc": "questions_qtrrtc.json",
}

def load_questions(subject="atbm"):
    filename = SUBJECT_FILES.get(subject, "questions.json")
    json_path = os.path.join(os.path.dirname(__file__), filename)
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"Không tìm thấy file {json_path}.")
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/questions")
def get_questions():
    subject = request.args.get("subject", "atbm")
    return jsonify(load_questions(subject))

if __name__ == "__main__":
    app.run(debug=True, port=5000)