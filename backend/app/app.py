from app.models.models import db, User
from app.config.config import Config
# from app.cache import cache

from flask import Flask
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS





app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

jwt = JWTManager(app)
# cache.init_app(app)



CORS(app)
CORS(
    app,
    resources={
        r"/*": {
            "origins": "*",
            "supports_credentials": True,
            "Access-Control-Allow-Credentials": True,
        }
    },
)





from app.resources.authentication.register import *
from app.resources.authentication.login import *
from app.resources.parkinglot.user_operations import *
from app.resources.parkinglot.admin_operations import *

with app.app_context():
    db.create_all()
    if bool(Config.ADMIN_EMAIL) != bool(Config.ADMIN_PASSWORD):
        raise RuntimeError("Set both ADMIN_EMAIL and ADMIN_PASSWORD to configure the admin account.")

    if Config.ADMIN_EMAIL and Config.ADMIN_PASSWORD:
        admin = User.query.filter_by(email=Config.ADMIN_EMAIL).first()
        if admin and admin.role != 'admin':
            raise RuntimeError("ADMIN_EMAIL is already assigned to a non-admin account.")

        if not admin:
            admin = User.query.filter_by(email='admin@gmail.com', role='admin').first()

        if not admin:
            admin = User(full_name='admin', role='admin')

        admin.email = Config.ADMIN_EMAIL
        admin.password_hash = generate_password_hash(Config.ADMIN_PASSWORD)
        admin.role = 'admin'
        db.session.add(admin)
        db.session.commit()


