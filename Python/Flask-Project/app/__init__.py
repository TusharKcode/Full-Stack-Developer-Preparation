from flask import Flask
from app.config import Config
from app.extensions import db, migrate, login_manager

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    from app.routes.auth_routes import auth_bp
    app.register_blueprint(auth_bp)

    return app