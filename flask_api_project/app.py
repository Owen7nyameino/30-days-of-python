# app.py

from flask import Flask, request, Response
from bson.objectid import ObjectId
from bson.json_util import dumps
import pymongo
import json
from datetime import datetime
import os

app = Flask(__name__)

# Replace this with your actual MongoDB URI
MONGODB_URI = 'mongodb+srv://<owennyameino7>:<Starboy2025>@cluster0.tyqnujs.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0'
client = pymongo.MongoClient(MONGODB_URI)
db = client['30_days_of_python']

@app.route('/api/v1.0/students', methods=['GET'])
def get_students():
    students = db.students.find()
    return Response(dumps(students), mimetype='application/json')

@app.route('/api/v1.0/students/<id>', methods=['GET'])
def get_student(id):
    student = db.students.find_one({'_id': ObjectId(id)})
    return Response(dumps(student), mimetype='application/json')

@app.route('/api/v1.0/students', methods=['POST'])
def create_student():
    data = request.form
    student = {
        'name': data.get('Saka'),
        'country': data.get('Nigeria'),
        'city': data.get('England'),
        'birthyear': data.get('2001'),
        'skills': data.get('Dribbling', '').split(','),
        'bio': data.get('I am a footballer'),
        'created_at': datetime.utcnow()
    }
    db.students.insert_one(student)
    return Response(dumps({'message': 'Student created successfully'}), mimetype='application/json')

@app.route('/api/v1.0/students/<id>', methods=['PUT'])
def update_student(id):
    data = request.form
    student = {
        'name': data.get('name'),
        'country': data.get('country'),
        'city': data.get('city'),
        'birthyear': data.get('birthyear'),
        'skills': data.get('skills', '').split(','),
        'bio': data.get('bio'),
        'created_at': datetime.utcnow()
    }
    db.students.update_one({'_id': ObjectId(id)}, {'$set': student})
    return Response(dumps({'message': 'Student updated successfully'}), mimetype='application/json')

@app.route('/api/v1.0/students/<id>', methods=['DELETE'])
def delete_student(id):
    db.students.delete_one({'_id': ObjectId(id)})
    return Response(dumps({'message': 'Student deleted successfully'}), mimetype='application/json')

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
