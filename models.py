from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class ResumeData(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    filename = db.Column(db.String(200))

    score = db.Column(db.Integer)

    skills = db.Column(db.String(500))