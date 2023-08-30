from flask import render_template, flash, redirect, url_for, request
from app import app, db

from app.forms import ClassForm, RegistrationForm
from app.models import Class, Major, Student


@app.before_request
def initDB(*args, **kwargs):
    if app.got_first_request:
        db.create_all()
    if not Major.query.all():
        db.session.add(Major(name="CS", department="Computer Science"))
        db.session.add(Major(name="MATH", department="Mathematics"))
        db.session.add(Major(name="PHYS", department="Physics"))
        db.session.commit()


@app.route("/", methods=["GET"])
@app.route("/index", methods=["GET"])
def index():
    allclasses = Class.query.all()
    return render_template("index.html", title="Course List", classes=allclasses)


@app.route("/createclass/", methods=["GET", "POST"])
def createClass():
    form = ClassForm()
    if form.validate_on_submit():
        newClass = Class(
            coursenum=form.coursenum.data,
            title=form.title.data,
            major=form.major.data.name,
        )
        db.session.add(newClass)
        db.session.commit()
        flash("Class" + newClass.major + "-" + newClass.coursenum + " created!")
        return redirect(url_for("index"))
    return render_template("create_class.html", form=form)


@app.route("/register/", methods=["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        newStudent = Student(
            username=form.username.data,
            firstname=form.firstname.data,
            lastname=form.lastname.data,
            email=form.email.data,
            address=form.address.data,
        )
        newStudent.set_password(form.password.data)
        db.session.add(newStudent)
        db.session.commit()
        flash("Student " + newStudent.username + " created!")
        return redirect(url_for("index"))
    return render_template("register.html", form=form)
