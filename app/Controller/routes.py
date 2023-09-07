from flask import Blueprint, render_template, flash, redirect, url_for, request
from app import db

from app.Controller.forms import ClassForm, EditForm
from app.Model.models import Class
from flask_login import current_user, login_required
from config import Config

routes_blueprint = Blueprint("routes", __name__)
routes_blueprint.template_folder = Config.TEMPLATES_FOLDER


@routes_blueprint.route("/", methods=["GET"])
@routes_blueprint.route("/index", methods=["GET"])
@login_required
def index():
    allclasses = Class.query.all()
    return render_template(
        "index.html",
        title="Course List",
        classes=allclasses,
    )


@routes_blueprint.route("/createclass/", methods=["GET", "POST"])
@login_required
def createclass():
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
        return redirect(url_for("routes.index"))
    return render_template("create_class.html", form=form)


@routes_blueprint.route("/display_profile", methods=["GET"])
@login_required
def display_profile():
    return render_template("display_profile.html", student=current_user)


@routes_blueprint.route("/edit_profile", methods=["GET", "POST"])
@login_required
def edit_profile():
    form = EditForm()
    if request.method == "POST":
        if form.validate_on_submit():
            current_user.firstname = form.firstname.data
            current_user.lastname = form.lastname.data
            current_user.email = form.email.data
            current_user.address = form.address.data
            if form.password.data:
                current_user.set_password(form.password.data)
            db.session.commit()
            flash("Student " + current_user.username + " updated!")
            return redirect(url_for("routes.display_profile"))
    else:
        form.firstname.data = current_user.firstname
        form.lastname.data = current_user.lastname
        form.email.data = current_user.email
        form.address.data = current_user.address
    return render_template("edit_profile.html", form=form)


@routes_blueprint.route("/roster/<classid>", methods=["GET"])
@login_required
def roster(classid):
    theclass = Class.query.filter_by(id=classid).first()
    return render_template("roster.html", title="Class Roster", current_class=theclass)


@routes_blueprint.route("/enroll/<classid>", methods=["POST"])
@login_required
def enroll(classid):
    theclass = Class.query.filter_by(id=classid).first()
    current_user.enroll(theclass)
    db.session.commit()
    flash("You have enrolled in " + theclass.major + "-" + theclass.coursenum)
    return redirect(url_for("routes.index"))


@routes_blueprint.route("/unenroll/<classid>", methods=["POST"])
@login_required
def unenroll(classid):
    theclass = Class.query.filter_by(id=classid).first()
    current_user.unenroll(theclass)
    db.session.commit()
    flash("You have unenrolled in " + theclass.major + "-" + theclass.coursenum)
    return redirect(url_for("routes.index"))
