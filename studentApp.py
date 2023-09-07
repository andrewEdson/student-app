from app import db
from app.Model.models import Major
from flask_login import current_user
from datetime import datetime
from config import Config
from app import create_app

app = create_app(Config)


@app.before_request
def initDB(*args, **kwargs):
    if app.got_first_request:
        db.create_all()
    if not Major.query.all():
        db.session.add(Major(name="CS", department="Computer Science"))
        db.session.add(Major(name="MATH", department="Mathematics"))
        db.session.add(Major(name="PHYS", department="Physics"))
        db.session.commit()


@app.before_request
def before_request():
    if current_user.is_authenticated:
        current_user.last_seen = datetime.utcnow()
        db.session.commit()


if __name__ == "__main__":
    app.run(debug=True)
