from datetime import datetime
from app import db


class UserDatabase(db.Model):
    __tablename__ = "user_databases"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, unique=True)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)

    tables = db.relationship(
        "UserTable", backref="database", lazy=True, cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<UserDatabase {self.name}>"


class UserTable(db.Model):
    __tablename__ = "user_tables"

    id = db.Column(db.Integer, primary_key=True)
    database_id = db.Column(
        db.Integer, db.ForeignKey("user_databases.id"), nullable=False
    )
    name = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)

    columns = db.relationship(
        "UserColumn", backref="table", lazy=True, cascade="all, delete-orphan"
    )

    __table_args__ = (
        db.UniqueConstraint("database_id", "name", name="uq_database_table_name"),
    )

    def __repr__(self):
        return f"<UserTable {self.name}>"


class UserColumn(db.Model):
    __tablename__ = "user_columns"

    id = db.Column(db.Integer, primary_key=True)
    table_id = db.Column(db.Integer, db.ForeignKey("user_tables.id"), nullable=False)
    name = db.Column(db.String(255), nullable=False)
    data_type = db.Column(db.String(50), nullable=False)
    position = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint("table_id", "name", name="uq_table_column_name"),
    )

    def __repr__(self):
        return f"<UserColumn {self.name}>"
