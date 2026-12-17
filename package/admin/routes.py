from flask import render_template, request, redirect, url_for, flash, make_response, session
from package.models import db, Doctor, Patient, Specialty
from package.admin import admin
from werkzeug.security import generate_password_hash, check_password_hash
# from package.pages_routes import specialties, doctors


@admin.route('/')
@admin.route('/login/')
def admin_login():
    return 'Admin login'

@admin.route('/dashboard/')
def admin_dashboard():

    return 'Admin Dashboard'

@admin.route('/view/')
def admin_view():

    return

@admin.route('/add/doctor/')
def add_doctor():
    fname = request.form.get('firstname')
    lname = request.form.get('lastname')
    email = request.form.get('email')
    phone = request.form.get('phone')
    spec_id = request.form.get('specs')
    specialties = db.session.query(Specialty).all()
    license_no = request.form.get('license')
    
        
        
    if fname==''or lname==''or email=='' or phone=='' or spec_id=='' or license_no=='':
        flash('All fields are required', category='danger')
        return redirect(url_for('admin.create_doc'))
    else:
        return render_template('admin/add_doctor.html', specialties=specialties)

   

@admin.route('/add/specialty/')
def add_specialty():
    
    return render_template('admin/add_specialty.html')



@admin.route('/add/patient/')
def add_patient():

    return 'Add patient'

@admin.route('/add/admin/')
def add_admin():

    return 'Add Admin'

@admin.route('/logout/')
def admin_logout():

    return 'logout'



@admin.route('/create_spec/', methods=['POST'])
def create_spec():
    specname = request.form.get('specialty_name')
    desc = request.form.get('description')
    if specname=='' or desc=='':
        flash('All fields are required', category='danger')
        return redirect(url_for('add_specialty'))

    s = Specialty(specialty=specname, description=desc)
    db.session.add(s)
    db.session.commit()
    flash('The Specialty was created successfully', category='success')
    # return redirect(url_for('specialties'))  
    return 'Done add spec'

@admin.route('/create_doc/', methods=['POST'])
def create_doc():
    fname = request.form.get('firstname')
    lname = request.form.get('lastname')
    email = request.form.get('email')
    phone = request.form.get('phone')
    spec_id = request.form.get('specs')
    license_no = request.form.get('license')
    password = request.form.get('password')
    password_hash = generate_password_hash(password)

    if fname==''or lname==''or email=='' or phone=='' or spec_id=='' or license_no=='' or password=='':
        flash('All fields are required', category='danger')
        return redirect(url_for('admin/add_doctor'))

    d = Doctor(first_name=fname, last_name=lname, email=email, phone=phone, spec_id=spec_id, license_no=license_no, password=password_hash)
    db.session.add(d)
    db.session.commit()
    flash('The Doctor was added successfully', category='success')
    return redirect(url_for('admin/add_doctor'))  