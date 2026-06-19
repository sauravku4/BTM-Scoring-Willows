from flask import (
    Flask,
    render_template,
    redirect,
    request,
    session,
    flash,
    url_for
)

from config import Config
from models import db
from models import Match
from models import Player

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def home():

    matches = Match.query.order_by(
        Match.match_datetime.asc()
    ).all()

    return render_template(
        "home.html",
        matches=matches
    )

from admin import admin

app.register_blueprint(admin)

from auth import auth

app.register_blueprint(auth)

from player import player

app.register_blueprint(player)

from team_selection import team

app.register_blueprint(team)

from pdf_export import pdf

app.register_blueprint(pdf)