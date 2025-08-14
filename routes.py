from io import BytesIO
from flask import render_template,  Flask,redirect,url_for , request, flash, session,send_file
from flask_wtf import FlaskForm

from werkzeug.security import generate_password_hash
from functools import wraps

from wtforms import FileField, SubmitField,SelectField
from wtforms.validators import InputRequired
from werkzeug.utils import secure_filename
import os

from app import app
from models import db, Users,Service_proffesional,Service,Booking

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

app.config['SECRET_KEY'] = 'supersecretkey'
app.config['UPLOAD_FOLDER'] = 'static/cvfiles'
class UploadFileForm(FlaskForm):
    file = FileField("File", validators=[InputRequired()])
    submit = SubmitField("UploadFile")

class ServiceProfessionalForm(FlaskForm):
    service_name = SelectField('Service_name', coerce=int)
    submit = SubmitField('submit')

    def __init__(self, *args, **kwargs):
        super(ServiceProfessionalForm, self).__init__(*args, **kwargs)
        self.service_name.choices = [(s.Service_id, s.Service_name) for s in Service.query.all()]
    
    
    
    
#login required 
def login_required(f): # This function code was taken from cs50x problem set 9 - Finance
   

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)

    return decorated_function

@app.route('/',methods=['GET'])
def index():
   
    return render_template('login_role.html')

@app.route('/login/user')
def login_1():
    return render_template('user_login.html')

@app.route('/login/user',methods = ['POST'])
def login_1_post():
        session.clear()
        username = request.form.get("username")
        password = request.form.get("password")
        # Ensure username was submitted
        if not username:
            flash("Must provide username")
            return redirect("/login/user")

        # Ensure password was submitted
        elif not password:
            flash("Must provide password")
            return redirect("/login/user")

        # Query database for username
        user = Users.query.filter_by(username=username).first()
        if user == None: 
            flash("Invalid username ")
            return redirect("/login/user")
        if not user.check_password(password):
              flash("Invalid password")
              return redirect("/login/user")
        session['user_id'] = user.id 
        session['username'] = user.username  
    
        return redirect("/user_dashboard")


@app.route('/login/service_proffesional')
def login_2():
    return render_template('proffesional_login.html')

@app.route('/login/service_proffesional',methods = ['POST'])
def login_2_post():
        session.clear()
        username = request.form.get("username")
        password = request.form.get("password")
        # Ensure username was submitted
        
        if not username:
            flash("Must provide username")
            return redirect("/login/service_proffesional")

        # Ensure password was submitted
        elif not password:
            flash("Must provide password")
            return redirect("/login/service_proffesional")

        # Query database for username
        service_proffesional = Service_proffesional.query.filter_by(username=username).first()


        if service_proffesional.status == 'Accepted':
          
            if service_proffesional == None: 
                flash("Invalid username ")
                return redirect("/login/service_proffesional")
            if not service_proffesional.check_password(password):
                flash("Invalid password")
                return redirect("/login/service_proffesional")
            session['proff_id'] = service_proffesional.id   
               
            session['username'] = service_proffesional.username  
            flash(f"Logged in as {service_proffesional.username}")
   
            return redirect("/proff_dashboard")
        elif service_proffesional.status == 'Rejected':
            flash("You are Blocked Wait for Approval ")
            return redirect("/login/service_proffesional")
        
        


@app.route('/register/proffesional')
def register_1():
    return render_template('register_proffesional.html',services = Service.query.all()) 
@app.route("/register/proffesional", methods=["POST", "GET"])
def register():
    services = Service.query.all()
    
    form = UploadFileForm()

    if request.method == 'POST':


            Service_name = request.form.get("Service_name")
            file = form.file.data
        
            filename = secure_filename(file.filename)
            file.save(os.path.join(os.path.abspath(os.path.dirname(__file__)), app.config['UPLOAD_FOLDER'],secure_filename(file.filename)))
            file_data=open(os.path.join(os.path.abspath(os.path.dirname(__file__)), 
                                   app.config['UPLOAD_FOLDER'], 
                                   filename), 'rb') 
            document_data = file_data.read()
            username = request.form.get("username")
            password = request.form.get("password")
            name = request.form.get("name")
            phone = request.form.get("phone")
        
            exp = request.form.get("exp")
            Description = request.form.get("Description")
            document = request.files.get('file')
            service = request.form.get("service")
                    
            
            existing_user = Service_proffesional.query.filter_by(username=username).first()
            if existing_user:
                flash("Username already exists!")
                return redirect("/register/proffesional")
            
            new_proff = Service_proffesional(username=username, password_hash=generate_password_hash(password), name=name ,phone=phone, Description=Description,document=document_data,exp=exp,service=service)#,Service_type=Service_type service=service,)
            db.session.add(new_proff)
            db.session.commit()
            flash(f"{username} added successfully!")

            return redirect("/")

    
    
    else:
        return ("errror ")  

@app.route('/register')
def register_2():
    return render_template('register_user.html') 
@app.route("/register", methods=["POST", "GET"])
def register_2_post():
    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")
        name = request.form.get("name")
        phone = request.form.get("phone")

        
        
        existing_user = Users.query.filter_by(username=username).first()
        if existing_user:
            flash("Username already exists!")
            return redirect("/register")
        
        new_user = Users(username=username, password_hash=generate_password_hash(password), name=name ,phone=phone)
        db.session.add(new_user)
        db.session.commit()
        flash(f"{username} added successfully!")
        return redirect("/")

    else:
        return ("errror ")  
     

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect("/")







@app.route('/admin_dashboard')
@login_required
def admin_dashboard():
    return render_template('admin_dashboard.html',services = Service.query.all(),proffs = Service_proffesional.query.all(),bookings = Booking.query.all())

@app.route('/admin/add_service')
def add_service():
    return render_template('add_services.html') 

@app.route('/admin/add_service' , methods=["POST", "GET"])
def add_service_1():
 
        Service_id = request.form.get("Service_id")
        Service_name = request.form.get("Service_name")
        
        price = request.form.get("price")
        Description = request.form.get("Description")
        new_service = Service(Service_id=Service_id, Service_name=Service_name, price=price ,Description=Description)
        db.session.add(new_service)
        db.session.commit()
        flash(f"{Service_name} added successfully!")
        return redirect("/admin_dashboard")

@app.route('/edit_service/<int:Service_id>', methods=['GET', 'POST'])
def edit_service(Service_id):
    service = Service.query.get(Service_id)
    if request.method == 'POST':
        service.Service_name = request.form['Service_name']
        service.price = request.form['price']
        db.session.commit()
        return redirect(url_for('services'))
    return render_template('edit_service.html', Service=service)  
@app.route('/delete_service/<int:Service_id>')
def delete_service(Service_id):
    service = Service.query.get(Service_id)
    db.session.delete(service)
    db.session.commit()
    return redirect("/admin_dashboard")
@app.route('/all_bookings')
def all_bookings():
    
    if session.get('username') != 'admin':
        flash("Unauthorized access!")
        return redirect(url_for('index'))
    
    bookings = Booking.query.all()
    return render_template('all_bookings.html', bookings=bookings)

@app.route('/approve_block')
def approve_block():
    return render_template('approve_block.html',proffs = Service_proffesional.query.all())
@app.route('/approve_block/<int:id>',methods=['POST', 'GET'])
def approve_block1(id):
   # id = request.form.get('id')
    if id is None:
        return 'Error: id is required', 400
    action = request.form.get('action')
    proff = Service_proffesional.query.get(id)
    if action == 'Accept':
        proff.status = 'Accepted'
    elif action == 'Reject':
        proff.status = 'Rejected'
    db.session.commit()
    return redirect(url_for('admin_dashboard',proffs = Service_proffesional.query.all()))
@app.route('/view_document/<int:professional_id>')
def view_document(professional_id):
    professional = Service_proffesional.query.get_or_404(professional_id)
    document = professional.document

    return send_file(BytesIO(document), as_attachment=True, download_name='document.pdf')
     

@app.route('/user_dashboard')
@login_required

def user_dashboard():
    user = Users.query.filter_by(id=session["user_id"]).first()
    user_id = session.get('user_id')
    username = session.get('username')
    
    #check if user is admin 
    if user.username == "admin":
       return redirect(url_for('admin_dashboard', username=username))

    else:
        return render_template('user_dashboard.html', user=user,services = Service.query.all(),bookings = Booking.query.filter_by(user_id=user_id).all())
    
@app.route('/book_service/<int:Service_id>', methods=['POST','GET'])
def book_service(Service_id):
    user_id = session.get('user_id')
    username = session.get('username')  
    if user_id is None:
        return ("serror")

    service = Service.query.get(Service_id)
    booking = Booking(
        service_id=service.Service_id,
        user_id=user_id,
        service_name=service.Service_name,
        username=username
    )

    db.session.add(booking)
    db.session.commit()
    return 'Service booked successfully!' 
@app.route('/cart', methods=['GET', 'POST'])
def cart():
    user_id = session.get('user_id')
    if not user_id:
        flash("Please log in to access your cart.")
        return redirect(url_for('login'))

    user = Users.query.get(user_id)
    bookings = Booking.query.filter_by(user_id=user_id).all()
   
    professionals = Service_proffesional.query.all()
    service_professionals = {}
    for prof in professionals:
        service_professionals.setdefault(prof.service, []).append(prof)
    if request.method == 'POST':
        
       # booking_id = request.form.get('booking_id')
        booking_id = request.form.get('booking_id')
        professional_service_username = request.form.get('professional_service_username')
        if not booking_id:
            flash("Invalid booking ID provided.")
            return redirect(url_for('cart'))

        # Update the booking with the selected professional
        booking = Booking.query.get(booking_id)
        booking.professional_service_username  = professional_service_username
            
        if not booking:
            return "Error: Booking not found", 404 
     
        db.session.add(booking)
        db.session.commit()
        flash(f" {professional_service_username} Booking updated successfully!")
        return redirect(url_for('cart'))
    return render_template(
        'cart.html',
        user=user,
        bookings=bookings,
        
        service_professionals=service_professionals,
      
        
     )


@app.route('/submit_feedback/<int:booking_id>', methods=['POST','Get'])
def submit_feedback(booking_id):
    user_id = session.get('user_id')
    if not user_id:
        flash("Please log .")
        return redirect(url_for('login_1'))

    booking = Booking.query.get(booking_id)
  
    if request.method == 'POST':
        feedback = request.form.get('feedback')
        rating = request.form.get('rating')

        if not feedback or not rating:
            flash("Feedback and rating are required.")
            return redirect(url_for('user_dashboard'))

        try:
            rating = int(rating)
            if rating < 1 or rating > 5:
                raise ValueError
        except ValueError:
            flash("Rating must be an integer between 1 and 5.")
            return redirect('/user_dashboard')

        # Update booking with feedback and rating, set status to Closed
        booking.feedback = feedback
        booking.rating = rating
        booking.status = "Closed"
        db.session.commit()

        flash(f"Feedback submitted for Booking #{booking_id}.")
        return redirect(url_for('user_dashboard'))
    return render_template('submit_feedback.html', booking=booking)

@app.route('/proff_dashboard', methods=['GET', 'POST'])
def proff_dash():
    proff = Service_proffesional.query.filter_by(id=session["proff_id"]).first()
    proff_id = session.get('proff_id')
    professional_service_username = session.get('username')
    bookings = Booking.query.filter_by(professional_service_username=proff.name).all()
    return render_template('proff_dashboard.html',proff=proff,bookings=bookings)
@app.route('/update_booking_status/<int:booking_id>', methods=['POST'])
def update_booking_status(booking_id):
    booking_id = request.form['booking_id']
    action = request.form['action']
    booking = Booking.query.get(booking_id)
    if action == 'Accept':
        booking.status = 'Accepted'
    elif action == 'Reject':
        booking.status = 'Rejected'
    db.session.commit()
    return redirect(url_for('proff_dash'))
    
@app.route('/profile')
def profile():
    
    return redirect("profile")







if __name__ == '__main__':
    app.run(debug = True )
