import pytest
from app.services import database_service


class TestDatabaseRoutes:
    def test_list_databases(self, client, app):
        with app.app_context():
            database_service.create_database("test_db")
        response = client.get("/databases/")
        assert response.status_code == 200
        assert b"test_db" in response.data

    def test_list_databases_empty(self, client):
        response = client.get("/databases/")
        assert response.status_code == 200
        assert b"No databases yet" in response.data

    def test_create_database_get(self, client):
        response = client.get("/databases/create")
        assert response.status_code == 200
        assert b"Create Database" in response.data

    def test_create_database_post(self, client, app):
        response = client.post(
            "/databases/create",
            data={"name": "new_db", "description": "Test"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"new_db" in response.data
        with app.app_context():
            db = database_service.get_database_by_name("new_db")
            assert db is not None

    def test_create_database_post_no_name(self, client):
        response = client.post(
            "/databases/create", data={"name": ""}, follow_redirects=True
        )
        assert response.status_code == 200
        assert b"Database name is required" in response.data

    def test_create_database_duplicate(self, client, app):
        with app.app_context():
            database_service.create_database("test_db")
        response = client.post(
            "/databases/create",
            data={"name": "test_db"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"already exists" in response.data

    def test_view_database(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db", "Description")
            db_id = db.id
        response = client.get(f"/databases/{db_id}")
        assert response.status_code == 200
        assert b"test_db" in response.data
        assert b"Description" in response.data

    def test_view_database_not_found(self, client):
        response = client.get("/databases/999", follow_redirects=True)
        assert response.status_code == 200
        assert b"Database not found" in response.data

    def test_edit_database_get(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.get(f"/databases/{db_id}/edit")
        assert response.status_code == 200
        assert b"Edit Database" in response.data

    def test_edit_database_get_not_found(self, client):
        response = client.get("/databases/999/edit", follow_redirects=True)
        assert response.status_code == 200
        assert b"Database not found" in response.data

    def test_edit_database_post(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.post(
            f"/databases/{db_id}/edit",
            data={"name": "updated_db", "description": "Updated"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"updated_db" in response.data
        with app.app_context():
            db = database_service.get_database(db_id)
            assert db.name == "updated_db"

    def test_edit_database_post_no_name(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.post(
            f"/databases/{db_id}/edit",
            data={"name": ""},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"Database name is required" in response.data

    def test_edit_database_duplicate_name(self, client, app):
        with app.app_context():
            database_service.create_database("other_db")
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.post(
            f"/databases/{db_id}/edit",
            data={"name": "other_db"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert b"already exists" in response.data

    def test_delete_database(self, client, app):
        with app.app_context():
            db = database_service.create_database("test_db")
            db_id = db.id
        response = client.post(
            f"/databases/{db_id}/delete", follow_redirects=True
        )
        assert response.status_code == 200
        assert b"deleted successfully" in response.data
        with app.app_context():
            assert database_service.get_database(db_id) is None

    def test_delete_database_not_found(self, client):
        response = client.post("/databases/999/delete", follow_redirects=True)
        assert response.status_code == 200
        assert b"Database not found" in response.data

    def test_index_redirect(self, client):
        response = client.get("/")
        assert response.status_code == 302
        assert "/databases/" in response.location
