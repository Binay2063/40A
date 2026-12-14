from flask import Flask
import config
from app.models.database import Database
def create_app():
    # STEP 1: Create the Flask application
    app = Flask(__name__)
    app.secret_key = config.SECRET_KEY

    # STEP 2: Initialize database tables
    with app.app_context():
        Database.create_tables()

    # Register route blueprints using OOP route classes
    from app.routes.userroutes import AuthRoutes
    auth_routes = AuthRoutes()
    app.register_blueprint(auth_routes.register())

    from app.routes.adminroutes import AdminRoutes
    admin_routes=AdminRoutes()
    app.register_blueprint(admin_routes.registerBlueprint(),url_prefix="/admin")

    return app