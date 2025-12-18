# Deployment Tasks

## Prerequisites
1. PostgreSQL server running on 192.168.2.3:5433
2. Python 3.11+
3. uv package manager

## Initial Deployment

### 1. Create Database
```sql
CREATE DATABASE untable;
```

### 2. Clone and Setup
```bash
git clone <repository-url>
cd untable
uv venv
source .venv/bin/activate
uv pip install -e .
```

### 3. Configure Environment
```bash
cp .env.example .env
# Edit .env with your database credentials
```

### 4. Run Migrations
```bash
alembic upgrade head
```

### 5. Start Application
```bash
python run.py
```

## Production Deployment

### Using Gunicorn
```bash
uv pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app()"
```

### Environment Variables Required
- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: Flask secret key for sessions
- `FLASK_ENV`: Set to "production"

## Database Migrations

### Creating a New Migration
```bash
alembic revision -m "description of changes"
```

### Applying Migrations
```bash
alembic upgrade head
```

### Rolling Back
```bash
alembic downgrade -1
```
