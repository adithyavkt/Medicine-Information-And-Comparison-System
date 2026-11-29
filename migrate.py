import os
import sqlite3
from pathlib import Path


def migrate():
    database_url = os.getenv("DATABASE_URL", "sqlite:///medicines.db")
    if not database_url.startswith("sqlite:"):
        raise RuntimeError("This migration runner supports SQLite databases only")

    path_value = database_url.replace("sqlite:///", "", 1)
    if path_value.startswith("/"):
        database_path = Path(path_value)
    else:
        database_path = Path(__file__).resolve().parent / "instance" / path_value

    database_path.parent.mkdir(parents=True, exist_ok=True)
    migration_directory = Path(__file__).resolve().parent / "migrations"

    connection = sqlite3.connect(database_path)
    try:
        connection.execute("CREATE TABLE IF NOT EXISTS schema_migration (name VARCHAR(255) PRIMARY KEY, applied_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP)")

        applied = {row[0] for row in connection.execute("SELECT name FROM schema_migration")}
        for migration in sorted(migration_directory.glob("*.sql")):
            tables = {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}

            if migration.name == "001_initial_schema.sql":
                if "medicine" in tables:
                    if migration.name not in applied:
                        connection.execute("INSERT INTO schema_migration (name) VALUES (?)", (migration.name,))
                        connection.commit()
                    continue
            elif migration.name in applied:
                continue

            if migration.name == "002_medicine_details.sql":
                columns = {row[1] for row in connection.execute("PRAGMA table_info(medicine)")}
                if "generic_name" not in columns:
                    connection.execute("ALTER TABLE medicine ADD COLUMN generic_name VARCHAR(120) NOT NULL DEFAULT ''")
                if "category" not in columns:
                    connection.execute("ALTER TABLE medicine ADD COLUMN category VARCHAR(80) NOT NULL DEFAULT ''")
                if "is_sample" not in columns:
                    connection.execute("ALTER TABLE medicine ADD COLUMN is_sample INTEGER NOT NULL DEFAULT 0 CHECK (is_sample IN (0, 1))")
                connection.execute("CREATE INDEX IF NOT EXISTS ix_medicine_category ON medicine(category)")
                connection.execute("CREATE INDEX IF NOT EXISTS ix_medicine_generic_name ON medicine(generic_name)")
            else:
                connection.executescript(migration.read_text(encoding="utf-8"))

            connection.execute("INSERT INTO schema_migration (name) VALUES (?)", (migration.name,))
            connection.commit()
            print(f"Applied migration {migration.name}")
    finally:
        connection.close()


if __name__ == "__main__":
    migrate()
