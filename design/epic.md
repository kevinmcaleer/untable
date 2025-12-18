# Untable - Airtable-like Interface

## Overview
Create an Airtable-like interface for tabular data in Python.

## Requirements
- Allow the user to create, edit, update and delete databases
- Allow the user to create, edit, update and delete tables within databases

## Implemented Features

### Database Management
- **Create Database**: Users can create new logical databases with a name and optional description
- **List Databases**: View all databases in a tabular format showing name, description, table count, and creation date
- **Edit Database**: Update database name and description
- **Delete Database**: Remove a database and all its tables (with confirmation)

### Table Management
- **Create Table**: Create tables within a database
- **List Tables**: View all tables within a database
- **Edit Table**: Rename tables
- **Delete Table**: Remove a table and all its columns (with confirmation)

### Column Management
- **Add Column**: Add columns to tables with supported data types (text, number, date, boolean)
- **Delete Column**: Remove columns from tables
- **View Column Schema**: See all columns in a table with their data types and positions

## Technical Implementation

### Tech Stack
- **Backend**: Flask + SQLAlchemy
- **Database**: PostgreSQL (192.168.2.3:5433)
- **Migrations**: Alembic
- **Frontend**: Bootstrap 5 + Jinja2
- **Testing**: pytest (96% code coverage)

### Project Structure
```
app/
├── __init__.py          # Flask app factory
├── config.py            # Environment configuration
├── models.py            # SQLAlchemy models
├── routes/
│   ├── databases.py     # Database CRUD endpoints
│   └── tables.py        # Table & Column CRUD endpoints
├── services/
│   ├── database_service.py
│   └── table_service.py
├── static/
│   ├── css/style.css
│   └── js/app.js
└── templates/           # Jinja2 templates
```

### Database Schema
See `design/database.dbml` for the full schema definition.

## Future Enhancements
- Row data storage and CRUD operations
- Data validation based on column types
- Import/export functionality (CSV, Excel)
- Search and filter capabilities
- User authentication
- API endpoints for programmatic access
