from models import db
from bson.objectid import ObjectId
from datetime import datetime

class Project:
    @staticmethod
    def create_project(user_id, title, description, theme, country_id=None):
        projects = db.projects
        project_data = {
            'user_id': ObjectId(user_id),
            'country_id': ObjectId(country_id) if country_id else None,
            'title': title,
            'description': description,
            'theme': theme,
            'progress': 0,
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        }
        result = projects.insert_one(project_data)
        return str(result.inserted_id)
    
    @staticmethod
    def get_projects_by_user(user_id):
        return list(db.projects.find({'user_id': ObjectId(user_id)}))
    
    @staticmethod
    def get_project_by_id(project_id):
        return db.projects.find_one({'_id': ObjectId(project_id)})
    
    @staticmethod
    def update_project(project_id, update_data):
        update_data['updated_at'] = datetime.now()
        db.projects.update_one(
            {'_id': ObjectId(project_id)},
            {'$set': update_data}
        )