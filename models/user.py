from models import db
from werkzeug.security import generate_password_hash, check_password_hash
from bson.objectid import ObjectId
from datetime import datetime

class User:
    @staticmethod
    def create_user(username, email, password):
        users = db.users
        if users.find_one({'email': email}):
            return None
        
        user_data = {
            'username': username,
            'email': email,
            'password': generate_password_hash(password),
            'created_at': datetime.now()
        }
        result = users.insert_one(user_data)
        return str(result.inserted_id)
    
    @staticmethod
    def get_user_by_email(email):
        return db.users.find_one({'email': email})
    
    @staticmethod
    def get_user_by_id(user_id):
        return db.users.find_one({'_id': ObjectId(user_id)})
    
    @staticmethod
    def check_password(user, password):
        return check_password_hash(user['password'], password)