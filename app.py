from flask import Flask, jsonify
from model import calculate_similarity
import os

app = Flask(__name__)

@app.route('/')
def home():
    return '<h2>✅ AI Resume Screening System is Running</h2><p>Go to <a href="/screen">/screen</a> to view results.</p>'


@app.route('/screen')
def screen_resumes():
    resumes = []
    resume_folder = "resumes"

    for file in os.listdir(resume_folder):
        with open(os.path.join(resume_folder, file), 'r', encoding='utf-8') as f:
            resumes.append(f.read())

    with open("job_description.txt", 'r', encoding='utf-8') as jd:
        job_description = jd.read()

    scores = calculate_similarity(resumes, job_description)

    results = {}
    for i, score in enumerate(scores):
        results[f"Resume {i+1}"] = round(float(score[0]) * 100, 2)

    return jsonify(results)

if __name__ == "__main__":
    
    app.run(host="0.0.0.0", port=5001, debug=True)
