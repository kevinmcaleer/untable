import logging
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services import database_service, table_service

logger = logging.getLogger(__name__)

bp = Blueprint("tables", __name__, url_prefix="/databases/<int:database_id>/tables")


@bp.route("/")
def list_tables(database_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    tables = table_service.list_tables(database_id)
    return render_template("tables/list.html", database=database, tables=tables)


@bp.route("/create", methods=["GET", "POST"])
def create_table(database_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()

        if not name:
            flash("Table name is required", "error")
            return render_template("tables/create.html", database=database)

        existing = table_service.get_table_by_name(database_id, name)
        if existing:
            flash("A table with that name already exists in this database", "error")
            return render_template("tables/create.html", database=database)

        table_service.create_table(database_id, name)
        flash(f"Table '{name}' created successfully", "success")
        return redirect(url_for("tables.list_tables", database_id=database_id))

    return render_template("tables/create.html", database=database)


@bp.route("/<int:table_id>")
def view_table(database_id, table_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    table = table_service.get_table(table_id)
    if table is None or table.database_id != database_id:
        flash("Table not found", "error")
        return redirect(url_for("tables.list_tables", database_id=database_id))

    columns = table_service.list_columns(table_id)
    return render_template(
        "tables/view.html", database=database, table=table, columns=columns
    )


@bp.route("/<int:table_id>/edit", methods=["GET", "POST"])
def edit_table(database_id, table_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    table = table_service.get_table(table_id)
    if table is None or table.database_id != database_id:
        flash("Table not found", "error")
        return redirect(url_for("tables.list_tables", database_id=database_id))

    if request.method == "POST":
        name = request.form.get("name", "").strip()

        if not name:
            flash("Table name is required", "error")
            return render_template("tables/edit.html", database=database, table=table)

        existing = table_service.get_table_by_name(database_id, name)
        if existing and existing.id != table_id:
            flash("A table with that name already exists in this database", "error")
            return render_template("tables/edit.html", database=database, table=table)

        table_service.update_table(table_id, name)
        flash(f"Table '{name}' updated successfully", "success")
        return redirect(
            url_for("tables.view_table", database_id=database_id, table_id=table_id)
        )

    return render_template("tables/edit.html", database=database, table=table)


@bp.route("/<int:table_id>/delete", methods=["POST"])
def delete_table(database_id, table_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    table = table_service.get_table(table_id)
    if table is None or table.database_id != database_id:
        flash("Table not found", "error")
        return redirect(url_for("tables.list_tables", database_id=database_id))

    name = table.name
    table_service.delete_table(table_id)
    flash(f"Table '{name}' deleted successfully", "success")
    return redirect(url_for("tables.list_tables", database_id=database_id))


@bp.route("/<int:table_id>/columns/add", methods=["POST"])
def add_column(database_id, table_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    table = table_service.get_table(table_id)
    if table is None or table.database_id != database_id:
        flash("Table not found", "error")
        return redirect(url_for("tables.list_tables", database_id=database_id))

    name = request.form.get("name", "").strip()
    data_type = request.form.get("data_type", "text").strip()

    if not name:
        flash("Column name is required", "error")
        return redirect(
            url_for("tables.view_table", database_id=database_id, table_id=table_id)
        )

    try:
        table_service.add_column(table_id, name, data_type)
        flash(f"Column '{name}' added successfully", "success")
    except ValueError as e:
        flash(str(e), "error")

    return redirect(
        url_for("tables.view_table", database_id=database_id, table_id=table_id)
    )


@bp.route("/<int:table_id>/columns/<int:column_id>/delete", methods=["POST"])
def delete_column(database_id, table_id, column_id):
    database = database_service.get_database(database_id)
    if database is None:
        flash("Database not found", "error")
        return redirect(url_for("databases.list_databases"))

    table = table_service.get_table(table_id)
    if table is None or table.database_id != database_id:
        flash("Table not found", "error")
        return redirect(url_for("tables.list_tables", database_id=database_id))

    column = table_service.get_column(column_id)
    if column is None or column.table_id != table_id:
        flash("Column not found", "error")
        return redirect(
            url_for("tables.view_table", database_id=database_id, table_id=table_id)
        )

    name = column.name
    table_service.delete_column(column_id)
    flash(f"Column '{name}' deleted successfully", "success")
    return redirect(
        url_for("tables.view_table", database_id=database_id, table_id=table_id)
    )
