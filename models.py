
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

db = SQLAlchemy()

class Users(db.Model):
    __tablname__= 'user'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(15), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    name = db.Column(db.String(15),nullable=False)
    phone = db.Column(db.Integer, nullable = False)
    is_admin = db.Column(db.Boolean, default=False,nullable=False)
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Service_proffesional(db.Model):
    __tablename__ = "service_proffesional"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    username = db.Column(db.String(15), unique=True, nullable=False)
    
    phone = db.Column(db.Integer, nullable = False)
    exp = db.Column(db.Integer,nullable=False)
    document = db.Column(db.LargeBinary, nullable=True)
    password_hash = db.Column(db.String(80), nullable=False)
    Description = db.Column(db.String(120), nullable=False)
    service = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(50), default="Rejected")
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Service(db.Model):
    __tablename__ = "Service"
    Service_id = db.Column(db.Integer, primary_key=True)
    Service_name = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Integer, nullable=False)
     
    Description = db.Column(db.String(180), nullable=False)
    def __repr__(self):
        return f"Service('{self.service_name}', '{self.price}')"

class Cart(db.Model):
    __tablename__ = "Cart"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False)
    Service_id = db.Column(db.Integer, primary_key=True)
    Service_name = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    

class Booking(db.Model):
    booking_id = db.Column(db.Integer, primary_key=True)
    service_id = db.Column(db.Integer, db.ForeignKey('Service.Service_id', name='fk_booking_service_id'))
    user_id = db.Column(db.Integer, nullable=False)
    service_name = db.Column(db.String(255), )
    username = db.Column(db.String(255), nullable=False)
    booking_date = db.Column(db.DateTime, default=datetime.utcnow)
    professional_service_username = db.Column(db.String(25), db.ForeignKey('service_proffesional.username'), nullable=True)
 
    status = db.Column(db.String(50), default="Pending")
    feedback = db.Column(db.Text, nullable=True)
    rating = db.Column(db.Integer, nullable=True)

    
    service = db.relationship('Service', backref=db.backref('bookings', lazy=True))
    service_proffesional = db.relationship('Service_proffesional', backref=db.backref('bookings',lazy=True))

    def __repr__(self):
        return f"<Booking {self.booking_id} for Service {self.service_name}>"

    
    
