import logging
from app import db
from app.models import UserDatabase

logger = logging.getLogger(__name__)


def create_database(name, description=None):
    database = UserDatabase(name=name, description=description)
    db.session.add(database)
    db.session.commit()
    logger.info(f"Created database: {name}")
    return database


def list_databases():
    return UserDatabase.query.order_by(UserDatabase.created_at.desc()).all()


def get_database(database_id):
    return UserDatabase.query.get(database_id)


def get_database_by_name(name):
    return UserDatabase.query.filter_by(name=name).first()


def update_database(database_id, name=None, description=None):
    database = get_database(database_id)
    if database is None:
        return None

    if name is not None:
        database.name = name
    if description is not None:
        database.description = description

    db.session.commit()
    logger.info(f"Updated database: {database.name}")
    return database


def delete_database(database_id):
    database = get_database(database_id)
    if database is None:
        return False

    name = database.name
    db.session.delete(database)
    db.session.commit()
    logger.info(f"Deleted database: {name}")
    return True
