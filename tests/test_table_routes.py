import pytest
from app.services import database_service, table_service


class TestTableRoutes:
    def test_list_tables(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table_service.create_table(db_id, "test_table")
        response = client.get(f"/databases/{db_id}/tables/")
        assert response.status_code == 200
        assert b"test_table" in response.data

    def test_list_tables_database_not_found(self, client):
        response = client.get("/databases/999/tables/", follow_redirects=True)
        assert response.status_code == 200
        assert b"Database not found" in response.data

    def test_create_table_get(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.get(f"/databases/{db_id}/tables/create")
        assert response.status_code == 200
        assert b"Create Table" in response.data

    def test_create_table_get_database_not_found(self, client):
        response = client.get("/databases/999/tables/create", follow_redirects=True)
        assert response.status_code == 200
        assert b"Database not found" in response.data

    def test_create_table_post(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.post(
            f"/databases/{db_id}/tables/create",
            data={"name": "new_table"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"new_table" in response.data

    def test_create_table_post_no_name(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.post(
            f"/databases/{db_id}/tables/create",
            data={"name": ""},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Table name is required" in response.data

    def test_create_table_duplicate(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table_service.create_table(db_id, "test_table")
        response = client.post(
            f"/databases/{db_id}/tables/create",
            data={"name": "test_table"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"already exists" in response.data

    def test_view_table(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
        response = client.get(f"/databases/{db_id}/tables/{table_id}")
        assert response.status_code == 200
        assert b"test_table" in response.data

    def test_view_table_database_not_found(self, client):
        response = client.get("/databases/999/tables/1", follow_redirects=True)
        assert response.status_code == 200
        assert b"Database not found" in response.data

    def test_view_table_not_found(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.get(f"/databases/{db_id}/tables/999", follow_redirects=True)
        assert response.status_code == 200
        assert b"Table not found" in response.data

    def test_edit_table_get(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
        response = client.get(f"/databases/{db_id}/tables/{table_id}/edit")
        assert response.status_code == 200
        assert b"Edit Table" in response.data

    def test_edit_table_post(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
        response = client.post(
            f"/databases/{db_id}/tables/{table_id}/edit",
            data={"name": "updated_table"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"updated_table" in response.data

    def test_edit_table_post_no_name(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
        response = client.post(
            f"/databases/{db_id}/tables/{table_id}/edit",
            data={"name": ""},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Table name is required" in response.data

    def test_delete_table(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
        response = client.post(
            f"/databases/{db_id}/tables/{table_id}/delete",
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"deleted successfully" in response.data

    def test_delete_table_not_found(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.post(
            f"/databases/{db_id}/tables/999/delete",
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Table not found" in response.data


class TestColumnRoutes:
    def test_add_column(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
        response = client.post(
            f"/databases/{db_id}/tables/{table_id}/columns/add",
            data={"name": "new_col", "data_type": "text"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"new_col" in response.data

    def test_add_column_no_name(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
        response = client.post(
            f"/databases/{db_id}/tables/{table_id}/columns/add",
            data={"name": "", "data_type": "text"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Column name is required" in response.data

    def test_add_column_invalid_type(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
        response = client.post(
            f"/databases/{db_id}/tables/{table_id}/columns/add",
            data={"name": "col", "data_type": "invalid"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Invalid data type" in response.data

    def test_delete_column(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
            column = table_service.add_column(table_id, "col1", "text")
            column_id = column.id
        response = client.post(
            f"/databases/{db_id}/tables/{table_id}/columns/{column_id}/delete",
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"deleted successfully" in response.data

    def test_delete_column_not_found(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
            table = table_service.create_table(db_id, "test_table")
            table_id = table.id
        response = client.post(
            f"/databases/{db_id}/tables/{table_id}/columns/999/delete",
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Column not found" in response.data

    def test_add_column_database_not_found(self, client):
        response = client.post(
            "/databases/999/tables/1/columns/add",
            data={"name": "col", "data_type": "text"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Database not found" in response.data

    def test_add_column_table_not_found(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.post(
            f"/databases/{db_id}/tables/999/columns/add",
            data={"name": "col", "data_type": "text"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Table not found" in response.data

    def test_delete_column_database_not_found(self, client):
        response = client.post(
            "/databases/999/tables/1/columns/1/delete",
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Database not found" in response.data

    def test_delete_column_table_not_found(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.post(
            f"/databases/{db_id}/tables/999/columns/1/delete",
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Table not found" in response.data
