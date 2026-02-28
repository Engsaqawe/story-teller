from flask import Flask
from flask_migrate import Migrate
from flask_login import LoginManager
from .config import Config
from .extensions import db, migrate, login_manager
import os

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = 'public.login'
    login_manager.login_message = None

    @login_manager.user_loader
    def load_user(user_id):
        from .models.user import User
        return User.query.get(int(user_id))

    # Register blueprints
    from .public.routes import public_bp
    from .public.interaction_routes import interaction_bp
    app.register_blueprint(public_bp)
    app.register_blueprint(interaction_bp)

    # Admin blueprint with hidden URL prefix
    from .admin.routes import admin_bp
    admin_url_prefix = os.environ.get('ADMIN_URL', '/control-panel-8392')
    app.register_blueprint(admin_bp, url_prefix=admin_url_prefix)

    return app