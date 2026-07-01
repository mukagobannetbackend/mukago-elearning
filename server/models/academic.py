from app import db

class Subject(db.Model):
    __bind_key__ = 'academic'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(20))
    grade_level = db.Column(db.String(10))

class Lesson(db.Model):
    __bind_key__ = 'content'
    id = db.Column(db.Integer, primary_key=True)
    subject_id = db.Column(db.Integer, nullable=False)
    title = db.Column(db.String(200), nullable=False)
    video_url = db.Column(db.String(255))
    teacher_notes = db.Column(db.Text)
    pdf_url = db.Column(db.String(255))
    audio_url = db.Column(db.String(255))
    summary = db.Column(db.Text)

class Quiz(db.Model):
    __bind_key__ = 'content'
    id = db.Column(db.Integer, primary_key=True)
    lesson_id = db.Column(db.Integer)
    title = db.Column(db.String(200))
    time_limit = db.Column(db.Integer) # in minutes
