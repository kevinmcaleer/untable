import logging
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services import database_service

logger = logging.getLogger(__name__)

bp = Blueprint("databases", __name__, url_prefix="/databases")


@bp.route("/")
def list_databases():
    databases = database_service.list_databases()
    return render_template("databases/list.html", databases=databases)


@bp.route("/create", methods=["GET", "POST"])
def create_database():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()

        if not name:
            flash("Database name is required", "error")
            return render_template("databases/create.html")

        existing = database_service.get_database_by_name(name)
        if existing:
            flash("A database with that name already exists", "error")
            return render_template("databases/create.html")

        database_service.create_database(name, description or None)
        flash(f"Database '{name}' created successfully", "success")
        return redirect(url_for("databases.list_databases"))

    return render_template("databases/create.html")


@bp.route("/<int:database_id>")
def view_database(database_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    return render_template("databases/view.html", database=database)


@bp.route("/<int:database_id>/edit", methods=["GET", "POST"])
def edit_database(database_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()

        if not name:
            flash("Database name is required", "error")
            return render_template("databases/edit.html", database=database)

        existing = database_service.get_database_by_name(name)
        if existing and existing.id != database_id:
            flash("A database with that name already exists", "error")
            return render_template("databases/edit.html", database=database)

        database_service.update_database(database_id, name, description or None)
        flash(f"Database '{name}' updated successfully", "success")
        return redirect(url_for("databases.view_database", database_id=database_id))

    return render_template("databases/edit.html", database=database)


@bp.route("/<int:database_id>/delete", methods=["POST"])
def delete_database(database_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    name = database.name
    database_service.delete_database(database_id)
    flash(f"Database '{name}' deleted successfully", "success")
    return redirect(url_for("databases.list_databases"))
