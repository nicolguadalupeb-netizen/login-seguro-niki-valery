from flask import Blueprint, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

from usuarios import USUARIOS

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    mensaje = ""
    if request.method == "POST":
        usuario = request.form["usuario"]
        contrasena = request.form["contrasena"]

        if usuario in USUARIOS:
            if check_password_hash(USUARIOS[usuario], contrasena):
                session["usuario"] = usuario
                return redirect(url_for("main.inicio"))

        mensaje = "Usuario o contraseña incorrectos"

    return render_template("login.html", mensaje=mensaje)

@auth_bp.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect(url_for("auth.login"))
