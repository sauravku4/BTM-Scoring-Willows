from flask import (
    Blueprint,
    send_file,
    redirect,
    session
)

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from models import (
    Match,
    Player
)

pdf = Blueprint(
    "pdf",
    __name__
)


@pdf.route(
    "/admin/export-pdf/<int:match_id>"
)
def export_pdf(match_id):

    if not session.get("admin"):
        return redirect("/login")

    match = Match.query.get_or_404(
        match_id
    )

    filename = (
        f"squad_{match_id}.pdf"
    )

    doc = SimpleDocTemplate(
        filename
    )

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            match.tournament_name,
            styles["Title"]
        )
    )

    story.append(
        Spacer(1, 20)
    )

    story.append(
        Paragraph(
            "Playing XI",
            styles["Heading2"]
        )
    )

    xi = Player.query.filter_by(
        match_id=match_id,
        selection_status="PLAYING_XI"
    ).all()

    for idx, player in enumerate(
        xi,
        start=1
    ):

        story.append(
            Paragraph(
                f"{idx}. {player.player_name}",
                styles["Normal"]
            )
        )

    story.append(
        Spacer(1, 20)
    )

    story.append(
        Paragraph(
            "Substitutes",
            styles["Heading2"]
        )
    )

    subs = Player.query.filter_by(
        match_id=match_id,
        selection_status="SUBSTITUTE"
    ).all()

    for idx, player in enumerate(
        subs,
        start=1
    ):

        story.append(
            Paragraph(
                f"{idx}. {player.player_name}",
                styles["Normal"]
            )
        )

    doc.build(story)

    return send_file(
        filename,
        as_attachment=True
    )