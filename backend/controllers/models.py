from controllers.database import db
from flask_security import UserMixin, RoleMixin, current_user

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    active = db.Column(db.Boolean(), default=True)


    fs_uniquifier = db.Column(db.String(255), unique=True, nullable=False)
    fs_token_uniquifier = db.Column(db.String(255), unique=True, nullable=False)


    roles = db.relationship('Role', secondary='user_roles')
    company = db.relationship('Company', backref='user', uselist=False)
    student = db.relationship('Student', backref='user', uselist=False)

class Role(db.Model, RoleMixin):
    id = db.Column(db.Integer(), primary_key=True, autoincrement=True)
    name = db.Column(db.String(80), unique=True)
    description = db.Column(db.String(255))

class UserRoles(db.Model):
    id = db.Column(db.Integer(), primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer(), db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer(), db.ForeignKey('role.id'))

class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(255), unique=True)
    location = db.Column(db.String(255))
    industry = db.Column(db.String(255))
    description = db.Column(db.String(255))
    approval_status_id = db.Column(db.Integer, db.ForeignKey('approval_status.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    drive_details = db.relationship('PlacementDrive', backref='company', lazy=True)
    placement_details = db.relationship('Placement', backref='company', lazy=True)


class PlacementDrive(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    min_cgpa = db.Column(db.Float, nullable=False, default=0.0)
    last_date = db.Column(db.Date)
    job_title = db.Column(db.String(255))
    remote_work = db.Column(db.Boolean, default=False)
    salary= db.Column(db.Integer)
    description = db.Column(db.String(255))
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'), nullable = False)
    status = db.Column(db.String(50), nullable=False, default='Ongoing')

    application_details = db.relationship('Application', backref='placement_drive', lazy=True)

class Placement(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'))
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'))
    job_title = db.Column(db.String(255))



class ApprovalStatus(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    status = db.Column(db.String(50), unique=True, nullable=False, default='Pending')

    company_details = db.relationship('Company', backref='approval_status', lazy=True)
    application_details = db.relationship('Application', backref='approval_status', lazy=True)



class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(255), nullable=False)
    cgpa = db.Column(db.Float, nullable=False, default=0.0)
    skills = db.Column(db.String(255))
    about = db.Column(db.String(255))
    resume_link = db.Column(db.String(255))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    placement_details = db.relationship('Placement', backref='student', lazy=True)
    application_details = db.relationship('Application', backref='student', lazy=True)




class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    application_date = db.Column(db.Date, nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'))
    placement_drive_id = db.Column(db.Integer, db.ForeignKey('placement_drive.id'))
    approval_status_id = db.Column(db.Integer, db.ForeignKey('approval_status.id'), nullable=False, default=1)
    interview_date = db.Column(db.Date)

    __table_args__ = (
        db.UniqueConstraint('student_id', 'placement_drive_id', name='unique_application'),
    )
