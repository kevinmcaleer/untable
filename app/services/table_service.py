import logging
from app import db
from app.models import UserTable, UserColumn

logger = logging.getLogger(__name__)

VALID_DATA_TYPES = ["text", "number", "date", "boolean"]


def create_table(database_id, name, columns=None):
    table = UserTable(database_id=database_id, name=name)
    db.session.add(table)
    db.session.flush()

    if columns:
        for position, col_data in enumerate(columns):
            column = UserColumn(
                table_id=table.id,
                name=col_data["name"],
                data_type=col_data.get("data_type", "text"),
                position=position,
            )
            db.session.add(column)

    db.session.commit()
    logger.info(f"Created table: {name}")
    return table


def list_tables(database_id):
    return (
        UserTable.query.filter_by(database_id=database_id)
        .order_by(UserTable.created_at.desc())
        .all()
    )


def get_table(table_id):
    return UserTable.query.get(table_id)


def get_table_by_name(database_id, name):
    return UserTable.query.filter_by(database_id=database_id, name=name).first()


def update_table(table_id, name):
    table = get_table(table_id)
    if table is None:
        return None

    table.name = name
    db.session.commit()
    logger.info(f"Updated table: {table.name}")
    return table


def delete_table(table_id):
    table = get_table(table_id)
    if table is None:
        return False

    name = table.name
    db.session.delete(table)
    db.session.commit()
    logger.info(f"Deleted table: {name}")
    return True


def add_column(table_id, name, data_type="text"):
    if data_type not in VALID_DATA_TYPES:
        raise ValueError(f"Invalid data type. Must be one of: {VALID_DATA_TYPES}")

    table = get_table(table_id)
    if table is None:
        return None

    max_position = (
        db.session.query(db.func.coalesce(db.func.max(UserColumn.position), -1))
        .filter_by(table_id=table_id)
        .scalar()
    )
    position = max_position + 1

    column = UserColumn(
        table_id=table_id, name=name, data_type=data_type, position=position
    )
    db.session.add(column)
    db.session.commit()
    logger.info(f"Added column {name} to table {table.name}")
    return column


def get_column(column_id):
    return UserColumn.query.get(column_id)


def update_column(column_id, name=None, data_type=None):
    column = get_column(column_id)
    if column is None:
        return None

    if name is not None:
        column.name = name
    if data_type is not None:
        if data_type not in VALID_DATA_TYPES:
            raise ValueError(f"Invalid data type. Must be one of: {VALID_DATA_TYPES}")
        column.data_type = data_type

    db.session.commit()
    logger.info(f"Updated column: {column.name}")
    return column


def delete_column(column_id):
    column = get_column(column_id)
    if column is None:
        return False

    name = column.name
    db.session.delete(column)
    db.session.commit()
    logger.info(f"Deleted column: {name}")
    return True


def list_columns(table_id):
    return (
        UserColumn.query.filter_by(table_id=table_id)
        .order_by(UserColumn.position)
        .all()
    )
