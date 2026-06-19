from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    session,
    flash,
    url_for
)

from datetime import datetime

from models import (
    db,
    Match,
    Player
)

admin = Blueprint(
    "admin",
    __name__
)


def is_admin():
    return session.get("admin")


@admin.route("/admin")
def dashboard():

    if not is_admin():
        return redirect("/login")

    matches = Match.query.order_by(
        Match.match_datetime.desc()
    ).all()

    return render_template(
        "admin_dashboard.html",
        matches=matches
    )


@admin.route(
    "/admin/create-match",
    methods=["GET", "POST"]
)
def create_match():

    if not is_admin():
        return redirect("/login")

    if request.method == "POST":

        tournament_name = request.form[
            "tournament_name"
        ]

        match_type = request.form[
            "match_type"
        ]

        venue = request.form[
            "venue"
        ]

        match_datetime = datetime.strptime(
            request.form[
                "match_datetime"
            ],
            "%Y-%m-%dT%H:%M"
        )

        match = Match(
            tournament_name=tournament_name,
            match_type=match_type,
            venue=venue,
            match_datetime=match_datetime
        )

        db.session.add(match)
        db.session.commit()

        flash("Match Created")

        return redirect("/admin")

    return render_template(
        "create_match.html"
    )


@admin.route(
    "/admin/edit-match/<int:match_id>",
    methods=["GET", "POST"]
)
def edit_match(match_id):

    if not is_admin():
        return redirect("/login")

    match = Match.query.get_or_404(
        match_id
    )

    if request.method == "POST":

        match.tournament_name = request.form[
            "tournament_name"
        ]

        match.match_type = request.form[
            "match_type"
        ]

        match.venue = request.form[
            "venue"
        ]

        match.match_datetime = datetime.strptime(
            request.form[
                "match_datetime"
            ],
            "%Y-%m-%dT%H:%M"
        )

        db.session.commit()

        flash(
            "Match Updated Successfully"
        )

        return redirect("/admin")

    return render_template(
        "edit_match.html",
        match=match
    )


@admin.route(
    "/admin/delete-match/<int:match_id>"
)
def delete_match(match_id):

    if not is_admin():
        return redirect("/login")

    match = Match.query.get_or_404(
        match_id
    )

    # Delete players first
    Player.query.filter_by(
        match_id=match.id
    ).delete()

    db.session.delete(match)

    db.session.commit()

    flash(
        "Match Deleted Successfully"
    )

    return redirect("/admin")


@admin.route(
    "/admin/remove-player/<int:player_id>"
)
def remove_player(player_id):

    if not is_admin():
        return redirect("/login")

    player = Player.query.get_or_404(
        player_id
    )

    match_id = player.match_id

    was_confirmed = (
        player.status ==
        "CONFIRMED"
    )

    db.session.delete(player)

    db.session.commit()

    if was_confirmed:

        waiting_player = Player.query.filter_by(
            match_id=match_id,
            status="WAITING"
        ).order_by(
            Player.joined_at.asc()
        ).first()

        if waiting_player:

            waiting_player.status = (
                "CONFIRMED"
            )

            db.session.commit()

    flash(
        "Player Removed"
    )

    return redirect(
        url_for(
            "player.match_details",
            match_id=match_id
        )
    )