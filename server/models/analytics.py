from app import db
from datetime import datetime

class Attendance(db.Model):
    __bind_key__ = 'analytics'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, nullable=False)
    lesson_id = db.Column(db.Integer)
    status = db.Column(db.String(20)) # present, absent
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class StudyProgress(db.Model):
    __bind_key__ = 'analytics'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, nullable=False)
    subject_id = db.Column(db.Integer)
    completion_percentage = db.Column(db.Float, default=0.0)

class Message(db.Model):
    __bind_key__ = 'communication'
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, nullable=False)
    receiver_id = db.Column(db.Integer, nullable=False)
    content = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
