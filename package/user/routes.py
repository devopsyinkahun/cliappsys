# from package  import demo
from flask import render_template, request, redirect, url_for, flash, make_response, session
from package.models import db, Patient


from package.user import user


@user.route('/')
@user.route('/home/')
def home():

    return render_template('user/index.html')

@user.route('/register/')
def user_register():
    return 'Register'


@user.route('/login/')
def user_login():

    return 'Login'


@user.route('/dashboard/')
def user_dashboard():

    return 'Dashboard'
