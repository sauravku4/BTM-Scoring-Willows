from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    session,
    flash,
    url_for
)

from config import Config

auth = Blueprint(
    "auth",
    __name__
)


@auth.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        username = request.form.get(
            "username"
        )

        password = request.form.get(
            "password"
        )

        if (
            username ==
            Config.ADMIN_USERNAME
            and
            password ==
            Config.ADMIN_PASSWORD
        ):

            session["admin"] = True

            flash(
                "Login Successful"
            )

            return redirect(
                "/admin"
            )

        flash(
            "Invalid Credentials"
        )

    return render_template(
        "login.html"
    )


@auth.route("/logout")
def logout():

    session.clear()

    flash("Logged Out")

    return redirect("/")