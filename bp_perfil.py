from flask import Blueprint, redirect, render_template, session, url_for

profile_bp = Blueprint("perfil", __name__)

@profile_bp.route("/perfil")
def perfil():
    if "usuario" not in session:
        return redirect(url_for("auth.login"))
    return render_template("perfil.html", usuario=session["usuario"])
