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
        return '/user/login/'

    return render_template('user/register.html', form=form)


@user.route('/login/', methods=['GET', 'POST'])
def user_login():

    form = LoginForm()

    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = Patient.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            return redirect('/users/dashboard/')


    return render_template('user/login.html', form=form)


@user.route('/dashboard/')
def user_dashboard():

    return 'Dashboard'
