from flask import Blueprint, render_template, request, url_for, redirect
from app import db
from app.models import Student
import re

#define a blueprint(a way to group routes)
bp = Blueprint('main', __name__)

#home page - list all students
@bp.route('/')
def index():
    students = Student.query.all()
    return render_template('index.html', students=students)

#add new students
@bp.route('/add', methods=['POST'])
def add_student():
    reg_no = request.form.get('reg_no')
    name = request.form.get('name')
    email = request.form.get('email')
    course = request.form.get('course')

    #intermidiate level validation
    errors = []
    #regex patterns
    email_pattern = r'^[\w\.-]+@[\w\-]+\.\w+$'
    reg_pattern = r'^(beda|bbit|bit|bcs|csc)/\d{4}/\d{3,6}$'

    #required fields
    if not reg_no or not name or not email or not course:
        errors.append("Please fill all fields")

    #prevent email in registration number
    if "@" in reg_no:
        errors.append("registration number cannot contain @")

    #registration number validation
    if not re.match(reg_pattern, reg_no):
        errors.append("registration must be like: bit/year/number")

    #email validation
    if not re.match(email_pattern, email):
        errors.append("invalid email format(use example@gmail.com)")

    #check for duplicates
    if Student.query.filter_by(reg_no=reg_no).first():
        errors.append("Registration already exists")

    if Student.query.filter_by(email=email).first():
        errors.append("Email already exists")

    #if any errors, return them to the same page
    if errors:
        students= Student.query.all()
        return render_template('index.html', errors=errors)

    #if validation passes
    new_student = Student(reg_no=reg_no, name=name, email=email, course=course)
    db.session.add(new_student)
    db.session.commit()

    return redirect(url_for('main.index'))

#delete student
@bp.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('main.index'))

#show edit form for a student
@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    student = Student.query.get_or_404(id)

    if request.method == 'POST':
        student.reg_no = request.form.get('reg_no')
        student.name = request.form.get('name')
        student.email = request.form.get('email')
        student.course = request.form.get('course')

        db.session.commit()
        return redirect(url_for('main.index'))
    return render_template('edit.html', student=student)
