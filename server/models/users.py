from app import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(20), nullable=False) # student, teacher, parent, school_admin, super_admin
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Profile details
    full_name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    school_id = db.Column(db.Integer) # Link to school if school_admin or teacher
    
class StudentProfile(db.Model):
    __tablename__ = 'student_profiles'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    grade_level = db.Column(db.String(10)) # S1, S2, S3, S4
    parent_id = db.Column(db.Integer) # Link to parent user id
