import pytest
from app.services import database_service
from app.models import UserDatabase


class TestDatabaseService:
    def test_create_database(self, app):
        with app.app_context():
            db = database_service.create_database("test_db", "Test description")
            assert db.id is not None
            assert db.name == "test_db"
            assert db.description == "Test description"

    def test_create_database_without_description(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            assert db.name == "test_db"
            assert db.description is None

    def test_list_databases(self, app):
        with app.app_context():
            database_service.create_database("db1")
            database_service.create_database("db2")
            databases = database_service.list_databases()
            assert len(databases) == 2

    def test_list_databases_empty(self, app):
        with app.app_context():
            databases = database_service.list_databases()
            assert len(databases) == 0

    def test_get_database(self, app):
        with app.app_context():
            created = database_service.create_database("test_db")
            fetched = database_service.get_database(created.id)
            assert fetched.name == "test_db"

    def test_get_database_not_found(self, app):
        with app.app_context():
            result = database_service.get_database(999)
            assert result is None

    def test_get_database_by_name(self, app):
        with app.app_context():
            database_service.create_database("test_db")
            fetched = database_service.get_database_by_name("test_db")
            assert fetched is not None
            assert fetched.name == "test_db"

    def test_get_database_by_name_not_found(self, app):
        with app.app_context():
            result = database_service.get_database_by_name("nonexistent")
            assert result is None

    def test_update_database(self, app):
        with app.app_context():
            created = database_service.create_database("test_db", "Old desc")
            updated = database_service.update_database(
                created.id, "new_name", "New desc"
            )
            assert updated.name == "new_name"
            assert updated.description == "New desc"

    def test_update_database_partial(self, app):
        with app.app_context():
            created = database_service.create_database("test_db", "Old desc")
            updated = database_service.update_database(created.id, name="new_name")
            assert updated.name == "new_name"
            assert updated.description == "Old desc"

    def test_update_database_not_found(self, app):
        with app.app_context():
            result = database_service.update_database(999, "name")
            assert result is None

    def test_delete_database(self, app):
        with app.app_context():
            created = database_service.create_database("test_db")
            result = database_service.delete_database(created.id)
            assert result is True
            assert database_service.get_database(created.id) is None

    def test_delete_database_not_found(self, app):
        with app.app_context():
            result = database_service.delete_database(999)
            assert result is False
