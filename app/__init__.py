import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from app.config import get_config

db = SQLAlchemy()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def create_app(config_class=None):
    app = Flask(__name__)

    if config_class is None:
        config_class = get_config()

    app.config.from_object(config_class)

    db.init_app(app)

    from app.routes import databases, tables

    app.register_blueprint(databases.bp)
    app.register_blueprint(tables.bp)

    @app.route("/")
    def index():
        from flask import redirect, url_for

        return redirect(url_for("databases.list_databases"))

    return app
