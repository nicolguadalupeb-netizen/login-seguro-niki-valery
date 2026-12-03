from secrets import token_hex

import os 
from flask import Flask

from bp_auth import auth_bp
from bp_main import main_bp
from bp_perfil import profile_bp

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or token_hex(32)

app.register_blueprint(auth_bp)
app.register_blueprint(main_bp)
app.register_blueprint(profile_bp)

if __name__ == "__main__":
    app.run()
