from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Match(db.Model):

    __tablename__ = "matches"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    tournament_name = db.Column(
        db.String(200),
        nullable=False
    )

    match_type = db.Column(
        db.String(20),
        nullable=False
    )

    venue = db.Column(
        db.String(255),
        nullable=False
    )

    match_datetime = db.Column(
        db.DateTime,
        nullable=False
    )

    status = db.Column(
        db.String(30),
        default="UPCOMING"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    players = db.relationship(
        "Player",
        backref="match",
        lazy=True,
        cascade="all, delete"
    )


class Player(db.Model):

    __tablename__ = "players"
    
    
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    match_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "matches.id"
        ),
        nullable=False
    )

    player_name = db.Column(
        db.String(100),
        nullable=False
    )

    phone_number = db.Column(
        db.String(20),
        nullable=False
    )

    status = db.Column(
        db.String(20),
        nullable=False
    )

    selection_status = db.Column(
        db.String(20),
        nullable=True
    )

    joined_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    __table_args__ = (
        db.UniqueConstraint(
            "match_id",
            "phone_number",
            name="unique_player_match"
        ),
    )
    def is_playing_xi(self):
        return self.selection_status == "PLAYING_XI"

    def is_substitute(self):
        return self.selection_status == "SUBSTITUTE"

    def __repr__(self):
        return f"<Player {self.player_name}>"