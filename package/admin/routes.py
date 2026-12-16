from flask import render_template, request, redirect, url_for, flash, make_response, session
from package.models import db, Doctor, Patient
from package.admin import admin


@admin.route('/')
@admin.route('/login/')
def admin_login():
    return 'Admin login'

@admin.route('/dashboard')
def admin_dashboard():

    return 'Admin Dashboard'
