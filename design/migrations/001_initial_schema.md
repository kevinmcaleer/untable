# Migration 001: Initial Schema

## Description
Creates the initial database schema for the Untable application.

## Tables Created

### user_databases
Stores metadata about user-created logical databases.

| Column | Type | Constraints |
|--------|------|-------------|
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(255) | NOT NULL, UNIQUE |
| description | TEXT | |
| created_at | TIMESTAMP | |
| updated_at | TIMESTAMP | |

### user_tables
Stores metadata about tables within user databases.

| Column | Type | Constraints |
|--------|------|-------------|
| id | INTEGER | PRIMARY KEY |
| database_id | INTEGER | NOT NULL, FK -> user_databases.id |
| name | VARCHAR(255) | NOT NULL |
| created_at | TIMESTAMP | |
| updated_at | TIMESTAMP | |

**Unique Constraint**: (database_id, name)

### user_columns
Stores column definitions for user tables.

| Column | Type | Constraints |
|--------|------|-------------|
| id | INTEGER | PRIMARY KEY |
| table_id | INTEGER | NOT NULL, FK -> user_tables.id |
| name | VARCHAR(255) | NOT NULL |
| data_type | VARCHAR(50) | NOT NULL |
| position | INTEGER | NOT NULL |
| created_at | TIMESTAMP | |

**Unique Constraint**: (table_id, name)

## Rollback
Drops all three tables in reverse order: user_columns, user_tables, user_databases.
