from models import db
from bson.objectid import ObjectId
from datetime import datetime

class Country:
    @staticmethod
    def create_country(user_id, name, description, regions):
        countries = db.countries
        country_data = {
            'user_id': ObjectId(user_id),
            'name': name,
            'description': description,
            'regions': regions,
            'population': 1000000,
            'gdp': 100000,
            'stability': 100,
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        }
        result = countries.insert_one(country_data)
        return str(result.inserted_id)
    
    @staticmethod
    def get_countries_by_user(user_id):
        return list(db.countries.find({'user_id': ObjectId(user_id)}))
    
    @staticmethod
    def get_country_by_id(country_id):
        return db.countries.find_one({'_id': ObjectId(country_id)})
    
    @staticmethod
    def update_country(country_id, update_data):
        update_data['updated_at'] = datetime.now()
        db.countries.update_one(
            {'_id': ObjectId(country_id)},
            {'$set': update_data}
        )