from flask import Blueprint, render_template, flash, redirect, url_for
from app import db

from app.Controller.auth_forms import RegistrationForm, LoginForm
from app.Model.models import Student
from flask_login import login_user, current_user, logout_user, login_required
from config import Config

auth_blueprint = Blueprint("auth", __name__)
auth_blueprint.template_folder = Config.TEMPLATES_FOLDER


@auth_blueprint.route("/register", methods=["GET", "POST"])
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
        return redirect(url_for("routes.index"))
    return render_template("register.html", form=form)


@auth_blueprint.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("routes.index"))
    form = LoginForm()
    if form.validate_on_submit():
        student = Student.query.filter_by(username=form.username.data).first()
        if (student is None) or (student.check_password(form.password.data) == False):
            flash("Invalid username or password")
            return redirect(url_for("auth.login"))
        login_user(student, remember=form.remember_me.data)
        return redirect(url_for("routes.index"))
    return render_template("login.html", form=form)


@auth_blueprint.route("/logout", methods=["GET"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("routes.index"))
