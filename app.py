from flask import Flask, render_template, request
from PyPDF2 import PdfReader
from models import db, ResumeData
import os

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Alagu@localhost/resume_analyzer'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

skills_list = [
    "python",
    "flask",
    "mysql",
    "html",
    "css",
    "javascript"
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():

    file = request.files['resume']

    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        reader = PdfReader(filepath)

        text = ""

        for page in reader.pages:
            text += page.extract_text()

        text = text.lower()

        matched_skills = []

        for skill in skills_list:
            if skill in text:
                matched_skills.append(skill)

        score = len(matched_skills) * 15

        if score > 100:
            score = 100

        resume_data = ResumeData(
            filename=file.filename,
            score=score,
            skills=','.join(matched_skills)
        )
        db.session.add(resume_data)
        db.session.commit()

        return render_template(
            'result.html',
            skills=matched_skills,
            score=score
        )

if __name__ == '__main__':
    app.run(debug=True)