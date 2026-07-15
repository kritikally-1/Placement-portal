from flask_restful import Resource
from flask import request, jsonify, make_response
from flask_security import utils, auth_token_required ,roles_accepted, current_user

from controllers.user_datastore import user_datastore
from controllers.database import db
from controllers.models import *

class CheckEmailAPI(Resource):
    def post(self):
        credentials = request.get_json()

        if not credentials:
            result = {
                'message': 'Credentials are required.' 
            }
            return make_response(jsonify(result), 400)

        email = credentials.get('email', None)

        if not email:
            result = {
                'message': 'Email is required.'
            }
            return make_response(jsonify(result), 400)

        user = user_datastore.find_user(email=email)
        if user:
            return make_response(jsonify({'available': False}), 200)
        else:
            return make_response(jsonify({'available': True}), 200)


class LoginAPI(Resource):
    def post(self):

        login_credentials = request.get_json()

        #data validation
        if not login_credentials:
            result = {
                'message': 'Login credentials are required'
            }
            return make_response(jsonify(result), 400)
        
        email = login_credentials.get('email',None)
        password = login_credentials.get('password',None)

        if not email or not password:
            result = {
                'message': 'Email and password are required'
            }
            return make_response(jsonify(result), 400)
        
        user = user_datastore.find_user(email=email)

        if not user :
            result = {
                'message': 'User not found.'
            }
            return make_response(jsonify(result), 404)
        
        if not utils.verify_password(password, user.password):
            result = {
                'message': 'Invalid password.',
                'entered': password,

            }
            return make_response(jsonify(result), 401)


        utils.login_user(user)
        auth_token = user.get_auth_token()

        

        response = {
            'message': 'Login successful.',
            'user_details': {
                'email': user.email,
                'auth_token': auth_token,
                'roles': [role.name for role in user.roles],
            }
        }

        return make_response(jsonify(response), 200)
    
class LogoutAPI(Resource):
    @auth_token_required  #authentication if user is logged in 
    #@roles_required('student') #ya fir roles req can pass list (['', '']) # authorization

    def post(self):
        utils.logout_user()
        response = {
            'message': 'Logout Successful.'
        }

        return make_response(jsonify(response),200)
    
class RegisterAPI(Resource):
    def post(self):
        creds = request.get_json()

        if not creds:
            result = {
                'message': 'Registration credentials are required.'
            }
            return make_response(jsonify(result), 400)
        
        email = creds.get('email', None)
        password = creds.get('password', None)
        role = creds.get('role', None)

        if not email or not password or not role:
            result = {
                'message': 'Email, password and role are required.'
            }
            return make_response(jsonify(result), 400)

        if user_datastore.find_user(email=email):
            result = {
                'message': 'User with this email already exists.'
            }
            return make_response(jsonify(result), 409)
        
        user_role = user_datastore.find_role(role)
        # if not user_role:
        #     result = {
        #         'message': f'Role "{role}" does not exist.'
        #     }
        #     return make_response(jsonify(result), 400)

        user_datastore.create_user(
            email=email,
            password=utils.hash_password(password),
            roles=[user_role]
        )

        db.session.commit()

        response = {
            'message': 'User registered successfully.',
            'user_details': {
                'email': email,
                'roles': [user_role.name]
            }
        }

        return make_response(jsonify(response), 201)

class AdminStatsAPI(Resource):

    @auth_token_required
    #@roles_accepted('admin')
    def get(self):

        total_companies = Company.query.count()
        total_students = Student.query.count()
        total_drives = PlacementDrive.query.count()
        total_applications = Application.query.count()

        result = {
            "total_companies": total_companies,
            "total_students": total_students,
            "total_drives": total_drives,
            "total_applications": total_applications,
            "role": current_user.roles[0].name if current_user.roles else 'No role assigned'
        }

        return make_response(jsonify(result), 200)



class CompanyMeAPI(Resource):

    @auth_token_required
    @roles_accepted('company')
    def get(self):

        company = current_user.company

        if not company:
            return make_response(jsonify({
                "exists": False
            }), 200)

        company_data = {
            "exists": True,
            "company": {
                "company_id": company.id,
                "name": company.name,
                "location": company.location,
                "industry": company.industry,
                "description": company.description,
                "approval_status": company.approval_status.status
            }
        }

        return make_response(jsonify(company_data), 200)
    
class StudentMeAPI(Resource):

    @auth_token_required
    @roles_accepted('student')
    def get(self):

        student = current_user.student

        if not student:
            return {"exists": False}, 200

        return {
            "exists": True,
            "student": {
                "id": student.id,
                "name": student.name,
                "cgpa": student.cgpa,
                "skills": student.skills,
                "about": student.about,
                "resume_link": student.resume_link,
                "user_id": student.user_id
            }
        }, 200