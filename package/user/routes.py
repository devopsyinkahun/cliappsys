# from package  import demo
from flask import render_template, request, redirect, url_for, flash, make_response, session

from package.models import db, Patient
from package.forms import RegisterForm, LoginForm
from werkzeug.security import generate_password_hash, check_password_hash


from package.user import user


@user.route('/')
@user.route('/home/')
def home():

    return render_template('user/index.html')

@user.route('/register/', methods=['GET', 'POST'])
def user_register():
    form = RegisterForm()
    if form.validate_on_submit():
        first_name = form.firstname.data #flaskform method to get data
        last_name = form.lastname.data
        email = form.email.data
        phone = form.phone.data
        password = form.password.data
        password_hash = generate_password_hash(password)
        user = Patient(first_name=first_name, last_name=last_name, email=email, phone=phone,password=password_hash)
        db.session.add(user)
        db.session.commit()
        flash('Your registration was successful', 'success')
        return render_template('user/login.html', form=form)

    return render_template('user/register.html', form=form)


@user.route('/login/', methods=['GET', 'POST'])
def user_login():

    form = LoginForm()

    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = Patient.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['firstname'] = user.first_name
            session['lastname'] = user.last_name
            flash('You are now logged in', 'success')
            return redirect(url_for('users.user_dashboard'))
        else:
            flash('Incorrect username or password', 'danger')
            return redirect(url_for('users.user_login'))
        
       

    return render_template('user/login.html', form=form)


@user.route('/dashboard/')
def user_dashboard():
    if 'user_id' not in session:
        flash('Please log in first', 'warning')
        return redirect(url_for('users.user_login'))

    return render_template('user/dashboard.html')

@user.route('/logout/', methods=['POST'])
def user_logout():
    if session.get('user_id') is not None:
        session.clear()
        flash('You are now logged out', 'danger')
        return redirect(url_for('users.user_login'))
   
    

@user.route('/get/session/')
def get_session():
    fullname = session.get('firstname')   # session['fullname'] another way
    return f'{fullname} '

@user.route('/delete/session/')
def delete_session():
    session.pop('firstname')
    # session.clear()
    return f'Session deleted successfully'
