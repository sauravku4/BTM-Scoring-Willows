from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    session,
    flash,
    url_for
)

from models import (
    db,
    Match,
    Player
)

team = Blueprint(
    "team",
    __name__
)


@team.route(
    "/admin/select-team/<int:match_id>",
    methods=["GET", "POST"]
)
def select_team(match_id):

    if not session.get("admin"):
        return redirect("/login")

    match = Match.query.get_or_404(
        match_id
    )

    players = Player.query.filter_by(
        match_id=match_id,
        status="CONFIRMED"
    ).order_by(
        Player.joined_at.asc()
    ).all()

    if request.method == "POST":

        Player.query.filter_by(
            match_id=match_id
        ).update(
            {"selection_status": None}
        )

        playing_xi = request.form.getlist(
            "playing_xi"
        )

        if len(playing_xi) != 11:

            flash(
                "Select exactly 11 players."
            )

            return redirect(
                url_for(
                    "team.select_team",
                    match_id=match_id
                )
            )

        for pid in playing_xi:

            player = Player.query.get(
                int(pid)
            )

            player.selection_status = (
                "PLAYING_XI"
            )

        substitutes = request.form.getlist(
            "substitute"
        )

        for pid in substitutes:

            player = Player.query.get(
                int(pid)
            )

            if (
                player.selection_status
                !=
                "PLAYING_XI"
            ):

                player.selection_status = (
                    "SUBSTITUTE"
                )

        db.session.commit()

        flash(
            "Team Saved"
        )

        return redirect(
            url_for(
                "player.match_details",
                match_id=match_id
            )
        )

    return render_template(
        "select_team.html",
        match=match,
        players=players
    )