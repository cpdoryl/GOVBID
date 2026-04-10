# Alembic - Database Migration Management

This directory contains SQLAlchemy database migrations for GovBid.

## Quick Start

### Generate initial migration (after updating models)
```bash
alembic revision --autogenerate -m "Initial schema"
```

### View pending migrations
```bash
alembic history
```

### Apply migrations to database
```bash
alembic upgrade head
```

### Rollback one migration
```bash
alembic downgrade -1
```

### Rollback to specific revision
```bash
alembic downgrade <revision_id>
```

## Migration Process

1. **Create Models**: Define models in `app/models/`
2. **Generate Migration**: `alembic revision --autogenerate -m "description"`
3. **Review Migration**: Check the generated file in `alembic/versions/`
4. **Apply Migration**: `alembic upgrade head`
5. **Commit**: Commit migration file to Git

## Files

- `env.py`: Main Alembic configuration and execution logic
- `script.py.mako`: Template for auto-generated migration files
- `versions/`: Numbered migration files (don't edit manually)

## Important

- Always review auto-generated migrations before applying
- Migrations must be reversible (include downgrade function)
- Test migrations in development first
- Never skip migrations in production
