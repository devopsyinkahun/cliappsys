from package  import demo
from flask import render_template, request, redirect, url_for,flash
from package.models import db, Specialty, Doctor
from package.pages_routes import specialties, doctors



@demo.route('/admin/view/')
def admin_view():
    doctors = db.session.query(Doctor).all()
    specialties = db.session.query(Specialty).all()
    return render_template('admin_view.html', doctors=doctors, specialties=specialties )

@demo.route('/admin/update/<int:id>', methods=['GET', 'POST'])
def admin_update(id):
    doctor = db.get_or_404(Doctor, id)
    specialties = Specialty.query.all()
    
    if request.method == 'POST':
        doctor.first_name = request.form.get('firstname')
        doctor.last_name = request.form.get('lastname')
        doctor.email = request.form.get('email')
        doctor.phone = request.form.get('phone')
        doctor.spec_id = request.form.get('specs')
        doctor.license_no = request.form.get('license')
        doctor.availability = request.form.get('availability')

        if not all([doctor.first_name, doctor.last_name, doctor.email, doctor.phone, doctor.spec_id, doctor.license_no]):
            flash('All fields are required', category='danger')
            return redirect(url_for('update.html', id=doctor.id))
        
        db.session.commit()
        flash('Doctor details updated successfully', category='success')
        return redirect(url_for('admin_view.html', id=doctor.id))

          
    return render_template('update.html', doctor=doctor, specialties=specialties)




@demo.route('/admin/delete/<int:id>')
def delete_doc(id):
    doc_del = db.get_or_404(Doctor, id)

    db.session.delete(doc_del)
    db.session.commit()
    return redirect('/admin/view/')