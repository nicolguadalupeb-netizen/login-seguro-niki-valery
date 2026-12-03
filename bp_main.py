from flask import Blueprint, redirect, render_template, session, url_for

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def inicio():
    if "usuario" not in session:
        return redirect(url_for("auth.login"))
    return render_template("bienvenida.html", usuario=session["usuario"])
