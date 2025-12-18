import pytest
from app.services import database_service, table_service
from app.models import UserTable, UserColumn


class TestTableService:
    def test_create_table(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            assert table.id is not None
            assert table.name == "test_table"
            assert table.database_id == db.id

    def test_create_table_with_columns(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            columns = [
                {"name": "col1", "data_type": "text"},
                {"name": "col2", "data_type": "number"},
            ]
            table = table_service.create_table(db.id, "test_table", columns)
            assert len(table.columns) == 2
            assert table.columns[0].name == "col1"
            assert table.columns[1].name == "col2"

    def test_list_tables(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table_service.create_table(db.id, "table1")
            table_service.create_table(db.id, "table2")
            tables = table_service.list_tables(db.id)
            assert len(tables) == 2

    def test_list_tables_empty(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            tables = table_service.list_tables(db.id)
            assert len(tables) == 0

    def test_get_table(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            created = table_service.create_table(db.id, "test_table")
            fetched = table_service.get_table(created.id)
            assert fetched.name == "test_table"

    def test_get_table_not_found(self, app):
        with app.app_context():
            result = table_service.get_table(999)
            assert result is None

    def test_get_table_by_name(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table_service.create_table(db.id, "test_table")
            fetched = table_service.get_table_by_name(db.id, "test_table")
            assert fetched is not None
            assert fetched.name == "test_table"

    def test_get_table_by_name_not_found(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            result = table_service.get_table_by_name(db.id, "nonexistent")
            assert result is None

    def test_update_table(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            created = table_service.create_table(db.id, "test_table")
            updated = table_service.update_table(created.id, "new_name")
            assert updated.name == "new_name"

    def test_update_table_not_found(self, app):
        with app.app_context():
            result = table_service.update_table(999, "name")
            assert result is None

    def test_delete_table(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            created = table_service.create_table(db.id, "test_table")
            result = table_service.delete_table(created.id)
            assert result is True
            assert table_service.get_table(created.id) is None

    def test_delete_table_not_found(self, app):
        with app.app_context():
            result = table_service.delete_table(999)
            assert result is False


class TestColumnService:
    def test_add_column(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            column = table_service.add_column(table.id, "col1", "text")
            assert column.id is not None
            assert column.name == "col1"
            assert column.data_type == "text"
            assert column.position == 0

    def test_add_column_increments_position(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            table_service.add_column(table.id, "col1", "text")
            table_service.add_column(table.id, "col2", "number")
            columns = table_service.list_columns(table.id)
            assert columns[0].position == 0
            assert columns[1].position == 1

    def test_add_column_invalid_type(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            with pytest.raises(ValueError):
                table_service.add_column(table.id, "col1", "invalid")

    def test_add_column_table_not_found(self, app):
        with app.app_context():
            result = table_service.add_column(999, "col1", "text")
            assert result is None

    def test_get_column(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            created = table_service.add_column(table.id, "col1", "text")
            fetched = table_service.get_column(created.id)
            assert fetched.name == "col1"

    def test_get_column_not_found(self, app):
        with app.app_context():
            result = table_service.get_column(999)
            assert result is None

    def test_update_column(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            column = table_service.add_column(table.id, "col1", "text")
            updated = table_service.update_column(column.id, name="new_name")
            assert updated.name == "new_name"

    def test_update_column_data_type(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            column = table_service.add_column(table.id, "col1", "text")
            updated = table_service.update_column(column.id, data_type="number")
            assert updated.data_type == "number"

    def test_update_column_invalid_type(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            column = table_service.add_column(table.id, "col1", "text")
            with pytest.raises(ValueError):
                table_service.update_column(column.id, data_type="invalid")

    def test_update_column_not_found(self, app):
        with app.app_context():
            result = table_service.update_column(999, name="name")
            assert result is None

    def test_delete_column(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            column = table_service.add_column(table.id, "col1", "text")
            result = table_service.delete_column(column.id)
            assert result is True
            assert table_service.get_column(column.id) is None

    def test_delete_column_not_found(self, app):
        with app.app_context():
            result = table_service.delete_column(999)
            assert result is False

    def test_list_columns(self, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            table = table_service.create_table(db.id, "test_table")
            table_service.add_column(table.id, "col1", "text")
            table_service.add_column(table.id, "col2", "number")
            columns = table_service.list_columns(table.id)
            assert len(columns) == 2
            assert columns[0].name == "col1"
            assert columns[1].name == "col2"
