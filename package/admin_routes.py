from package  import demo
from flask import render_template, request, redirect, url_for,flash
from package.models import db, Specialty, Doctor
from package.pages_routes import specialties, doctors



@demo.route('/admin/view/')
def admin_view():
    doctors = db.session.query(Doctor).all()
    specialties = db.session.query(Specialty).all()
    return render_template('admin_view.html', doctors=doctors, specialties=specialties )

@demo.route('/admin/update/')
def admin_update():
    return render_template('update.html')


@demo.route('/admin_update/<int:id>', methods=['GET', 'POST'])
def update_doc(id):
    doctor = db.get_or_404(Doctor, id)
    specialties = db.session.query(Specialty).all()

    if request.method == 'POST':
        fname = request.form.get('firstname')
        lname = request.form.get('lastname')
        email = request.form.get('email')
        phone = request.form.get('phone')
        spec_id = request.form.get('specs')
        license_no = request.form.get('license')
        

    if fname==''or lname==''or email=='' or phone=='' or spec_id=='' or license_no=='':
        flash('All fields are required', category='danger')
        return redirect(url_for('update.html', id=doctor.id))

    # u = Doctor(first_name=fname, last_name=lname, email=email, phone=phone, spec_id=spec_id, license_no=license_no)
    doctor.first_name = fname
    doctor.last_name = lname
    doctor.email = email
    doctor.phone = phone
    doctor.spec_id = spec_id
    doctor.license_no = license_no
    doctor.availability = bool(request.form.get('availability'))
    db.session.commit()
    flash('The Specialty was created successfully', category='success')
    return redirect(url_for('admin_view', doctors=doctor, specialties=specialties)) 

@demo.route('/admin/delete/<int:id>')
def delete_doc(id):
    doc_del = db.get_or_404(Doctor, id)

    db.session.delete(doc_del)
    db.session.commit()
    return redirect('/admin/view')