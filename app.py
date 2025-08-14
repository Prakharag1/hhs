from flask import Flask, redirect, render_template, request, session, flash
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os
app = Flask(__name__)
from models import db,Users,Service,Service_proffesional
import routes
from werkzeug.security import generate_password_hash



app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_TYPE'] = "filesystem"
app.config['SECRET_KEY'] = os.urandom(24)

migrate = Migrate(app, db)

db.init_app(app)
with app.app_context():
    db.drop_all()
    
with app.app_context():
    db.create_all()
with app.app_context():
    user = Users(id=1,username='admin', password_hash=generate_password_hash('admin'),name='admin',phone=7894)
    user1 = Users(id=2,username='prash', password_hash=generate_password_hash('prash'),name='prash',phone=5612)
    
    service_proff = Service_proffesional(id=1,name='prak',username='prak',password_hash=generate_password_hash('prash'),exp=2,phone=14725,Description='painting',service='Painting')
    with open('static\cvfiles\document1.pdf', 'rb') as file:
    # Read the contents of the file
        document_contents = file.read()
    
    # Assign the document contents to the user instance
        service_proff.document = document_contents
    service = Service(Service_id=1,Service_name='Painting',price=800,Description='Paint the wall of memories')
    service2 = Service(Service_id=2,Service_name='Cooking',price=800,Description='Paint the wall of memories')
    service3 = Service(Service_id=3,Service_name='Plumbing',price=700,Description='Paint the wall of memories')
    service4 = Service(Service_id=4,Service_name='Ac servicing',price=1000,Description='Paint the wall of memories')
    service5 = Service(Service_id=5,Service_name='Electrician',price=1200,Description='Paint the wall of memories')
    
    db.session.add(user)
    db.session.add(user1)
    db.session.add(service)
    db.session.add(service2)
    db.session.add(service3)
    db.session.add(service4)
    db.session.add(service5)
    db.session.add(service_proff)

    db.session.commit()



import routes

app.run(debug=True)
import routes