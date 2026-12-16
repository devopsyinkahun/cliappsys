from package  import demo
from flask import render_template, request, redirect, url_for,flash
from package.models import db, Specialty, Doctor


# @demo.route('/')
# @demo.route('/index/')
# def index():
#     return render_template('index.html')

@demo.route('/doctors/')
def doctors():
    doctors = db.session.query(Doctor).all()
    specialties = db.session.query(Specialty).all()
    return render_template('doctors.html', doctors=doctors, specialties=specialties)

@demo.route('/contact/')
def contact():
    return render_template('contact.html')

@demo.route('/specialties/')
def specialties():
    return render_template('specialties.html')

@demo.route('/add_doctor/')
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
        return redirect(url_for('create_doc'))
    else:
        return render_template('add_doctor.html', specialties=specialties)

@demo.route('/add_specialty/')
def add_specialty():
    return render_template('add_specialty.html')

@demo.route('/create_spec/', methods=['POST'])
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
    return redirect(url_for('specialties'))  

@demo.route('/create_doc/', methods=['POST'])
def create_doc():
    fname = request.form.get('firstname')
    lname = request.form.get('lastname')
    email = request.form.get('email')
    phone = request.form.get('phone')
    spec_id = request.form.get('specs')
    license_no = request.form.get('license')

    if fname==''or lname==''or email=='' or phone=='' or spec_id=='' or license_no=='':
        flash('All fields are required', category='danger')
        return redirect(url_for('add_doctor'))

    d = Doctor(first_name=fname, last_name=lname, email=email, phone=phone, spec_id=spec_id, license_no=license_no)
    db.session.add(d)
    db.session.commit()
    flash('The Specialty was created successfully', category='success')
    return redirect(url_for('add_doctor'))  
    

@demo.route('/get/specialties/')
def get_specialties():
    specialties = db.session.query(Specialty).all()
    return render_template('specialties', specialties=specialties)

@demo.route('/get/doctors/')
def get_doctors():
    specialties = db.session.query(Specialty).all()
    doctors = db.session.query(Doctor).all()
    return render_template('doctors', doctors=doctors, specialties=specialties)


# @demo.post('/create_doc/', methods='POST')
