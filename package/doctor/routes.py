from flask import render_template, request, redirect, url_for, flash, make_response, session
from package.models import db, Doctor, Patient, Specialty
from package.doctor import doctor
from package.forms import LoginForm
from werkzeug.security import check_password_hash, generate_password_hash


@doctor.route('/')
@doctor.route('/login/')
def doc_login():
    form = LoginForm()
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = Doctor.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['firstname'] = user.first_name
            session['lastname'] = user.last_name
            flash('You are now logged in', 'success')
            return redirect(url_for('users.user_dashboard'))
        else:
            flash('Incorrect username or password', 'danger')
            return redirect(url_for('users.user_login'))
        
        

    return render_template('docs/login.html', form=form)

    


    # return 'Doctors login'

@doctor.route('/home/')
def doc_home():

    return 'Doctors home'



@doctor.route('/dashboard/')
def dashboard():
    doctors = db.session.query(Doctor).all()
    specialties = db.session.query(Specialty).all()
    return render_template('docs/doctors.html', doctors=doctors, specialties=specialties)