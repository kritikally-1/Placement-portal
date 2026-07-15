from email.mime import application
from controllers.cache import cache
import json

from flask_restful import Resource
from datetime import datetime, timezone
from flask import request, jsonify, make_response
from flask_security import utils, auth_token_required, current_user, roles_accepted

from controllers.database import db
from controllers.models import *

#CRUD APIs for Placement Drives
# all working fine bas date kaise bhejni hai dhyan rakhna
class PlacementDriveAPI(Resource):
    @auth_token_required
    def get(self, drive_id=None):

        if drive_id:
            drive = PlacementDrive.query.get(drive_id)

            if not drive:
                return make_response(jsonify({'message': 'Placement Drive not found.'}), 404)

            if current_user.has_role('company'):
                if not current_user.company:
                    return {"message": "Company profile not found"}, 404
                if drive.company_id != current_user.company.id:
                    return {"message": "Unauthorized"}, 403    

            drive_data = {
                'id': drive.id,
                'min_cgpa': drive.min_cgpa,
                'last_date': drive.last_date.isoformat() if drive.last_date else None,
                'job_title': drive.job_title,
                'remote_work': drive.remote_work,
                'salary': drive.salary,
                'description': drive.description,
                'company_id': drive.company_id,
                'company_name': drive.company.name if drive.company else None,
                'status': drive.status
            }

            return make_response(jsonify(drive_data), 200)

        cache_key = "placement_drives_all"

        cached_data = cache.get(cache_key)

        if cached_data:
            return make_response(jsonify(json.loads(cached_data)), 200)

        if current_user.has_role('company'):
            if not current_user.company:
                return {"message": "Company profile not found"}, 404
            drives = PlacementDrive.query.filter_by(company_id=current_user.company.id).all()
        else:
            drives = PlacementDrive.query.all()

        drives_data = []

        for drive in drives:
            drives_data.append({
                'id': drive.id,
                'min_cgpa': drive.min_cgpa,
                'last_date': drive.last_date.isoformat() if drive.last_date else None,
                'job_title': drive.job_title,
                'remote_work': drive.remote_work,
                'salary': drive.salary,
                'description': drive.description,
                'company_id': drive.company_id,
                'company_name': drive.company.name if drive.company else None,
                'status': drive.status,
            })

        cache.setex(cache_key, 60, json.dumps(drives_data))

        return make_response(jsonify(drives_data), 200)
        
    @auth_token_required
    @roles_accepted('company')
    def post(self):
        #company = Company.query.filter_by(user_id=current_user.id).first()
        company = current_user.company
        if not company:
            return {"message": "Company not found"}, 404

        if not company.user.active:
            return {"message": "Company is blacklisted."}, 403

        if company.approval_status.status != "Approved":
            return {"message": "Company not approved yet."}, 403
        

        data = request.get_json()
        last_date = None
        last_date_str = data.get('last_date', None)
        if last_date_str:
            try:
                last_date = datetime.strptime(last_date_str, "%Y-%m-%d").date()
            except ValueError:
                return make_response(jsonify({'message': 'Invalid date format. Use YYYY-MM-DD.'}), 400)
        if not data:
            result = {
                'message': 'Request body is required.'
            }
            return make_response(jsonify(result), 400)
        
        min_cgpa = data.get('min_cgpa', 0.0)
        job_title = data.get('job_title', '')
        remote_work = data.get('remote_work', False)
        salary = data.get('salary', 0)
        description = data.get('description', '')
        status = data.get('status', 'Ongoing')

        #some validation can be added here
        #like cgpa kitni honi chahiye, last title me number ho dskat hai and all

        new_drive = PlacementDrive(
            min_cgpa=min_cgpa,
            last_date=last_date,
            job_title=job_title,
            remote_work=remote_work,
            salary=salary,
            description=description,
            company_id=company.id,
            status=status
        )
        db.session.add(new_drive)
        db.session.commit()
        result = {
            'message': 'Placement Drive created successfully.',
            'id': new_drive.id
        }
        return make_response(jsonify(result), 201)
    
    @auth_token_required
    @roles_accepted('company','admin')
    def put(self, drive_id):
        drive = PlacementDrive.query.get(drive_id)
        if not drive:
            result = {
                'message': 'Placement Drive not found.'
            }
            return make_response(jsonify(result), 404)
        
        data = request.get_json()
        last_date = None
        last_date_str = data.get('last_date', None)
        if last_date_str:
            try:
                last_date = datetime.strptime(last_date_str, "%Y-%m-%d").date()
                drive.last_date = last_date
            except ValueError:
                return make_response(jsonify({'message': 'Invalid date format. Use YYYY-MM-DD.'}), 400)
        if not data:
            result = {
                'message': 'Request body is required.'
            }
            return make_response(jsonify(result), 400)

        #company = Company.query.filter_by(user_id=current_user.id).first()
        company = current_user.company
        # if not company:
        #     result = {
        #         'message': 'Company not found.'
        #     }
        #     return make_response(jsonify(result), 404)
        if current_user.has_role('company'):
            if not company:
                return {"message": "Company not found."}, 404

            if drive.company_id != company.id:
                return {"message": "Unauthorized"}, 403

        
        drive.min_cgpa = data.get('min_cgpa', drive.min_cgpa)
        drive.job_title = data.get('job_title', drive.job_title)
        drive.remote_work = data.get('remote_work', drive.remote_work)
        drive.salary = data.get('salary', drive.salary)
        drive.description = data.get('description', drive.description)
        drive.status = data.get('status', drive.status)
        db.session.commit()
        result = {
            'message': 'Placement Drive updated successfully.',
            'placement_drive': {
                'id': drive.id,
                'min_cgpa': drive.min_cgpa,
                'last_date': drive.last_date.isoformat() if drive.last_date else None,
                'job_title': drive.job_title,
                'remote_work': drive.remote_work,
                'salary': drive.salary,
                'description': drive.description,
                'status': drive.status,
                'company_id': drive.company_id
            }
        }
        return make_response(jsonify(result), 200)
    
    @auth_token_required
    @roles_accepted('admin','company')
    def delete(self, drive_id):
        drive = PlacementDrive.query.get(drive_id)
        if not drive:
            result = {
                'message': 'Placement Drive not found.'
            }
            return make_response(jsonify(result), 404)
        
        company = current_user.company

        # company can delete only their drives
        if current_user.has_role('company'):
            if not company:
                return {"message": "Company not found"}, 404

            if drive.company_id != company.id:
                return {"message": "Unauthorized"}, 403
        
        Application.query.filter_by(placement_drive_id=drive.id).delete()
        
        db.session.delete(drive)
        db.session.commit()
        result = {
            'message': 'Placement Drive deleted successfully.'
        }
        return make_response(jsonify(result), 200)


# CRUD APIs for Companies
# get post working
class CompanyAPI(Resource):

    #current_user.hasroles wale me problem hai check karna baad me 
    @auth_token_required
    def get(self, company_id=None):

        if company_id:
            company = Company.query.get(company_id)
            if not company:
                result = {
                    'message': 'Company not found.'
                }
                return make_response(jsonify(result), 404)
            
            company_data = {
                'company_id': company.id,
                'name': company.name,
                'location': company.location,
                'industry': company.industry,
                'description': company.description,
                'approval_status': company.approval_status.status,
                'user_id': company.user_id,
                'active_status': company.user.active
            }
            
            return make_response(jsonify(company_data), 200)

        cache_key = "companies_all"

        cached_data = cache.get(cache_key)

        if cached_data:
            return make_response(jsonify(json.loads(cached_data)), 200)

        companies = Company.query.all()
        companies_data = []

        for company in companies:
            companies_data.append({
                'company_id': company.id,
                'name': company.name,
                'location': company.location,
                'industry': company.industry,
                'description': company.description,
                'approval_status': company.approval_status.status,
                'user_id': company.user_id,
                'active_status': company.user.active
            })

        cache.setex(cache_key, 60, json.dumps(companies_data))

        return make_response(jsonify(companies_data), 200)
    
    @auth_token_required
    @roles_accepted('company')
    def post(self):
        data = request.get_json()
        if not data:
            result = {
                'message': 'Request body is required.'
            }
            return make_response(jsonify(result), 400)
        
        name = data.get('name', '')
        location = data.get('location', '')
        industry = data.get('industry', '')
        description = data.get('description', '')
        

        #some validation can be added here
        #like cgpa kitni honi chahiye, last title me number ho dskat hai and all

        new_company = Company(
            name=name,
            location=location,
            industry=industry,
            description=description,
            approval_status_id=1,  # Default to 'Pending' status
            user_id=current_user.id, 
        )
        db.session.add(new_company)
        db.session.commit()
        result = {
            'message': 'Company created successfully.',
            'company_id': new_company.id
        }
        return make_response(jsonify(result), 201)
 
    @auth_token_required
    @roles_accepted('company', 'admin')
    def put(self, company_id):
        company = Company.query.get(company_id)
        if not company:
            result = {
                'message': 'Company not found.'
            }
            return make_response(jsonify(result), 404)
        
        data = request.get_json()
        if not data:
            result = {
                'message': 'Request body is required.'
            }
            return make_response(jsonify(result), 400)

        if str(data.get('approval_status_id')) == "3":
            user = company.user

            db.session.delete(company)
            db.session.delete(user)

            db.session.commit()

            return make_response(jsonify({"message": "Company rejected and removed from system."}), 200)
        
        company.name = data.get('name', company.name)
        company.location = data.get('location', company.location)
        company.industry = data.get('industry', company.industry)
        company.description = data.get('description', company.description)
        company.approval_status_id = data.get('approval_status_id', company.approval_status_id)
        company.user.active = data.get('active_status', company.user.active)


        db.session.commit()
        result = {
            'message': 'Company updated successfully.',
            'company': {
                'name': company.name,
                'location': company.location,
                'industry': company.industry,
                'description': company.description,
                'approval_status_id': company.approval_status_id,
                'company_id': company.id,
                'active_status': company.user.active
            }
        }
        return make_response(jsonify(result), 200)
    
    @auth_token_required
    @roles_accepted('company', 'admin')
    def delete(self, company_id):
        company = Company.query.get(company_id)
        if not company:
            result = {
                'message': 'Company not found.'
            }
            return make_response(jsonify(result), 404)
        
        user = company.user

        drives = PlacementDrive.query.filter_by(company_id=company.id).all()

        for drive in drives:
            Application.query.filter_by(placement_drive_id=drive.id).delete()

        PlacementDrive.query.filter_by(company_id=company.id).delete()

        Placement.query.filter_by(company_id=company.id).delete()

        db.session.delete(company)

        db.session.delete(user)

        db.session.commit()
        result = {
            'message': 'Company deleted successfully.'
        }
        return make_response(jsonify(result), 200)
    
    
#CRUD APIs for Students
# get post working
class StudentAPI(Resource):
    @auth_token_required
    def get(self, student_id=None):

        if student_id:
            student = Student.query.get(student_id)
            if not student:
                result = {
                    'message': 'Student not found.'
                }
                return make_response(jsonify(result), 404)
            
            student_data = {
                'id': student.id,
                'name': student.name,
                'cgpa': student.cgpa,
                'skills': student.skills,
                'about': student.about,
                'resume_link': student.resume_link,
                'user_id': student.user_id,
                'active_status': student.user.active
            }

            return make_response(jsonify(student_data), 200)

        cache_key = "students_all"

        cached_data = cache.get(cache_key)

        if cached_data:
            return make_response(jsonify(json.loads(cached_data)), 200)

        students = Student.query.all()
        students_data = []

        for student in students:
            students_data.append({
                'id': student.id,
                'name': student.name,
                'cgpa': student.cgpa,
                'skills': student.skills,
                'about': student.about,
                'resume_link': student.resume_link,
                'user_id': student.user_id,
                'active_status': student.user.active
            })

        cache.setex(cache_key, 60, json.dumps(students_data))

        return make_response(jsonify(students_data), 200)

        
    @auth_token_required
    @roles_accepted('student')
    def post(self):
        name = request.form.get('name', '')
        cgpa = request.form.get('cgpa', 0.0)
        skills = request.form.get('skills', '')
        about = request.form.get('about', '')
        resume = request.files.get('resume')
        if not name:
            result = {
                'message': 'Request body is required.'
            }
            return make_response(jsonify(result), 400)
        



        #some validation can be added here
        #like cgpa kitni honi chahiye, last title me number ho dskat hai and all
        resume_path = ''

        if resume:
            filepath = "static/resume_details/" + resume.filename
            resume.save(filepath)
            resume_path = filepath

        new_student = Student(
            
            name=name,
            cgpa=cgpa,
            skills=skills,
            about=about,
            resume_link=resume_path,
            user_id=current_user.id 
        )
        db.session.add(new_student)
        db.session.commit()
        result = {
            'message': 'Student created successfully.',
            'id': new_student.id
        }
        return make_response(jsonify(result), 201)

    
@auth_token_required
@roles_accepted('student','admin')
def put(self, student_id):
    student = Student.query.get(student_id)
    if not student:
        return make_response(jsonify({'message': 'Student not found.'}), 404)

    name = request.form.get('name', student.name)
    cgpa = request.form.get('cgpa', student.cgpa)
    skills = request.form.get('skills', student.skills)
    about = request.form.get('about', student.about)
    resume = request.files.get('resume')

    student.name = name
    student.cgpa = cgpa
    student.skills = skills
    student.about = about

    if resume:
        filepath = "static/resume_details/" + resume.filename
        resume.save(filepath)
        student.resume_link = filepath

    db.session.commit()

    result = {
        'message': 'Student updated successfully.',
        'student': {
            'id': student.id,
            'name': student.name,
            'cgpa': student.cgpa,
            'skills': student.skills,
            'about': student.about,
            'resume_link': student.resume_link,
            'user_id': student.user_id,
            'active_status': student.user.active
        }
    }

    return make_response(jsonify(result), 200)
    
    @auth_token_required
    @roles_accepted('student','admin')
    def delete(self, student_id):
        student = Student.query.get(student_id)
        if not student:
            result = {
                'message': 'Student not found.'
            }
            return make_response(jsonify(result), 404)
        
        db.session.delete(student)
        db.session.commit()
        result = {
            'message': 'Student deleted successfully.'
        }
        return make_response(jsonify(result), 200)
    

#CRUD APIs for Applications
#all working fine 
class ApplicationAPI(Resource):
    @auth_token_required
    def get(self, application_id=None):
        if application_id:
            application = Application.query.get(application_id)
            if not application:
                result = {
                    'message': 'Application not found.'
                }
                return make_response(jsonify(result), 404)
            
            application_data = {
                'id': application.id,
                'application_date': application.application_date.isoformat() if application.application_date else None,

                'student': {
                    'id': application.student.id,
                    'name': application.student.name,
                    'cgpa': application.student.cgpa,
                    'skills': application.student.skills,
                    'about': application.student.about,
                    'resume_link': application.student.resume_link,
                    'user_id': application.student.user_id
                },

                'placement_drive': {
                    'id': application.placement_drive.id,
                    'job_title': application.placement_drive.job_title,
                    'salary': application.placement_drive.salary,
                    'remote_work': application.placement_drive.remote_work,
                    'description': application.placement_drive.description,
                    'last_date': application.placement_drive.last_date.isoformat() if application.placement_drive.last_date else None,
                    'min_cgpa': application.placement_drive.min_cgpa,
                    'status': application.placement_drive.status,
                    'company_id': application.placement_drive.company_id,
                    'company_name': application.placement_drive.company.name if application.placement_drive.company else None
                },

                'approval_status': application.approval_status.status if application.approval_status else None
            }
            return make_response(jsonify(application_data), 200)
        else:
            if current_user.has_role('student'):
                if not current_user.student:
                    return make_response(jsonify([]), 200)
                applications = Application.query.filter_by(student_id=current_user.student.id).all()
            elif current_user.has_role('company'):
                company = current_user.company

                if not company:
                    return {"message": "Company profile not found"}, 404

                applications = []
                for drive in company.drive_details:
                    applications.extend(drive.application_details)
            
            else:
                applications = Application.query.all()
            applications_data = []
            for application in applications:
                applications_data.append({
            'id': application.id,
            'application_date': application.application_date.isoformat() if application.application_date else None,

            'student': {
                'id': application.student.id,
                'name': application.student.name,
                'cgpa': application.student.cgpa,
                'skills': application.student.skills,
                'about': application.student.about,
                'resume_link': application.student.resume_link,
                'user_id': application.student.user_id
            },

            'placement_drive': {
                'id': application.placement_drive.id,
                'job_title': application.placement_drive.job_title,
                'salary': application.placement_drive.salary,
                'remote_work': application.placement_drive.remote_work,
                'description': application.placement_drive.description,
                'last_date': application.placement_drive.last_date.isoformat() if application.placement_drive.last_date else None,
                'min_cgpa': application.placement_drive.min_cgpa,
                'status': application.placement_drive.status,
                'company_name': application.placement_drive.company.name if application.placement_drive.company else None,
                'company_id': application.placement_drive.company_id
            },

            'approval_status': application.approval_status.status if application.approval_status else None
        })
            return make_response(jsonify(applications_data), 200)

    @auth_token_required
    @roles_accepted('student','company')    
    def post(self):
        data = request.get_json()
        if not data:
            result = {
                'message': 'Request body is required.'
            }
            return make_response(jsonify(result), 400)
        
        student = current_user.student
        if not student:
            result = {
                'message': 'Student not found.'
            }
            return make_response(jsonify(result), 404)
        
        placement_drive_id = data.get('placement_drive_id', None)
        if not placement_drive_id:
            result = {
                'message': 'Placement Drive ID is required.'
            }
            return make_response(jsonify(result), 400)
        
        placement_drive = PlacementDrive.query.get(placement_drive_id)
        if not placement_drive:
            result = {
                'message': 'Placement Drive not found.'
            }
            return make_response(jsonify(result), 404)
        
        existing = Application.query.filter_by(student_id=student.id,placement_drive_id=placement_drive.id).first()
        if existing:
            return make_response(jsonify({'message': 'You have already applied to this placement drive.'}), 400)
                
        new_application = Application(
            application_date=datetime.now(timezone.utc),
            student_id=student.id,
            placement_drive_id=placement_drive.id
        )
        db.session.add(new_application)
        db.session.commit()
        result = {
            'message': 'Application submitted successfully.',
            'application': {
                'id': new_application.id,
                'application_date': new_application.application_date.isoformat() if new_application.application_date else None,
                'student_id': new_application.student_id,
                'placement_drive_id': new_application.placement_drive_id,
                'approval_status_id': new_application.approval_status_id
            }
        }
        return make_response(jsonify(result), 201)
    
    @auth_token_required
    @roles_accepted('company',)
    def put(self, application_id):
        application = Application.query.get(application_id)


        if not application:
            return {"message": "Application not found"}, 404

        if current_user.company.id != application.placement_drive.company_id:
            return {"message": "Unauthorized"}, 403

        if not current_user.active:
            return {"message": "Company is blacklisted."}, 403

        
        data = request.get_json()
        if not data:
            result = {
                'message': 'Request body is required.'
            }
            return make_response(jsonify(result), 400)
        interview_date_str = data.get('interview_date', None)

        if interview_date_str:
            try:
                interview_date = datetime.strptime(interview_date_str, "%Y-%m-%d").date()
                application.interview_date = interview_date
            except ValueError:
                return make_response(jsonify({
                    'message': 'Invalid interview date format. Use YYYY-MM-DD.'
                }), 400)
        application.approval_status_id = data.get('approval_status_id', application.approval_status_id)
        db.session.commit()
        result = {
            'message': 'Application status updated successfully.',
            'application': {
                'id': application.id,
                'application_date': application.application_date.isoformat() if application.application_date else None,
                'student_id': application.student_id,
                'placement_drive_id': application.placement_drive_id,
                'approval_status_id': application.approval_status_id,
                'interview_date': application.interview_date.isoformat() if application.interview_date else None
            }
        }
        return make_response(jsonify(result), 201)

    @auth_token_required
    @roles_accepted('student')
    def delete(self, application_id):
        application = Application.query.get(application_id)
        if not application:
            result = {
                'message': 'Application not found.'
            }
            return make_response(jsonify(result), 404)
        
        db.session.delete(application)
        db.session.commit()
        result = {
            'message': 'Application deleted successfully.'
        }
        return make_response(jsonify(result), 200)        

