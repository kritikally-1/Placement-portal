from flask import Flask
from flask_security import Security, utils



from flask_restful import Api
from flask_cors import CORS

from controllers.database import db
from controllers.config import Config
from controllers.user_datastore import user_datastore
from controllers.models import *


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    security = Security(app, user_datastore)

    api = Api(app, prefix='/api')

    with app.app_context():
        db.create_all()

        admin_role = user_datastore.find_or_create_role(name='admin', description='Administrator')
        student_role = user_datastore.find_or_create_role(name='student', description='Student')
        company_role = user_datastore.find_or_create_role(name='company', description='Company')

        if not user_datastore.find_user(email= 'admin@gmail.com'):
            user_datastore.create_user(
                email='admin@gmail.com',
                password=utils.hash_password('adminhello'),
                roles=[admin_role]
            )

        if not ApprovalStatus.query.first():
            statuses = ["Pending","Approved","Rejected","Shortlisted","Selected"]
            for s in statuses:
                db.session.add(ApprovalStatus(status=s))
    

        db.session.commit()
    
    return app, api

app, api = create_app()
CORS(app)

from controllers.authentication_api import LoginAPI, LogoutAPI, RegisterAPI, CheckEmailAPI, AdminStatsAPI, CompanyMeAPI, StudentMeAPI

api.add_resource(LoginAPI, '/login')
api.add_resource(LogoutAPI, '/logout')
api.add_resource(RegisterAPI, '/register')
api.add_resource(CheckEmailAPI, '/check_email')
api.add_resource(AdminStatsAPI, '/admin/stats')
api.add_resource(CompanyMeAPI, '/company/me')
api.add_resource(StudentMeAPI, '/student/me')

from controllers.crud_apis import  CompanyAPI, StudentAPI , ApplicationAPI, PlacementDriveAPI

api.add_resource(CompanyAPI, '/companies', '/companies/<int:company_id>')
api.add_resource(StudentAPI, '/students', '/students/<int:student_id>')
api.add_resource(ApplicationAPI, '/applications', '/applications/<int:application_id>')
api.add_resource(PlacementDriveAPI, '/placement_drives', '/placement_drives/<int:drive_id>')




if __name__ == '__main__':
    app.run(debug=True)