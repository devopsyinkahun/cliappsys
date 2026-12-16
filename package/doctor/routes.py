from flask import render_template, request, redirect, url_for, flash, make_response, session
from package.models import db, Doctor, Patient
from package.doctor import doctor


@doctor.route('/')
@doctor.route('/home/')
def doc_home():

    return 'Doctors home'

@doctor.route('/login/')
def doc_login():

    return 'Doctors login'

@doctor.route('/dashboard/')
def doc_dashboard():

    return 'Doctors dashboard'