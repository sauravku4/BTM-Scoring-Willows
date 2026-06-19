from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    flash,
    url_for,
    session
)

from datetime import (
    datetime,
    timedelta
)

import urllib.parse

from models import (
    db,
    Match,
    Player
)

from config import Config

player = Blueprint(
    "player",
    __name__
)


@player.route("/match/<int:match_id>")
def match_details(match_id):

    match = Match.query.get_or_404(
        match_id
    )

    confirmed_players = Player.query.filter_by(
        match_id=match_id,
        status="CONFIRMED"
    ).order_by(
        Player.joined_at.asc()
    ).all()

    waiting_players = Player.query.filter_by(
        match_id=match_id,
        status="WAITING"
    ).order_by(
        Player.joined_at.asc()
    ).all()

    playing_xi = Player.query.filter_by(
        match_id=match_id,
        selection_status="PLAYING_XI"
    ).all()

    substitutes = Player.query.filter_by(
        match_id=match_id,
        selection_status="SUBSTITUTE"
    ).all()

    share_text = urllib.parse.quote(

        f"""
🏏 {match.tournament_name}

Match Type: {match.match_type}

Venue: {match.venue}

Date: {match.match_datetime}

Join Squad:
https://YOUR-DOMAIN/match/{match.id}
"""

    )

    return render_template(
        "match_details.html",
        match=match,
        confirmed_players=confirmed_players,
        waiting_players=waiting_players,
        playing_xi=playing_xi,
        substitutes=substitutes,
        share_text=share_text
    )


@player.route(
    "/join/<int:match_id>",
    methods=["GET", "POST"]
)
def join_match(match_id):

    match = Match.query.get_or_404(
        match_id
    )

    registration_close_time = (
        match.match_datetime -
        timedelta(hours=12)
    )

    if datetime.now() >= registration_close_time:

        flash(
            "Registration Closed"
        )

        return redirect(
            url_for(
                "player.match_details",
                match_id=match_id
            )
        )

    if request.method == "POST":

        player_name = request.form[
            "player_name"
        ]

        phone_number = request.form[
            "phone_number"
        ]

        existing = Player.query.filter_by(
            match_id=match_id,
            phone_number=phone_number
        ).first()

        if existing:

            flash(
                "Already Registered"
            )

            return redirect(
                url_for(
                    "player.match_details",
                    match_id=match_id
                )
            )

        confirmed_count = Player.query.filter_by(
            match_id=match_id,
            status="CONFIRMED"
        ).count()

        status = (
            "CONFIRMED"
            if confirmed_count <
            Config.MAX_PLAYERS
            else "WAITING"
        )

        player = Player(
            match_id=match_id,
            player_name=player_name,
            phone_number=phone_number,
            status=status
        )

        db.session.add(player)

        db.session.commit()

        flash(
            f"Added to {status}"
        )

        return redirect(
            url_for(
                "player.match_details",
                match_id=match_id
            )
        )

    return render_template(
        "join_match.html",
        match=match
    )