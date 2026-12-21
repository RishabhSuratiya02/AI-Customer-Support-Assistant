
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, MetaData, select, text

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


def get_database_url(variable):
    url = os.getenv(variable)

    if not url:
        raise ValueError(f"{variable} is missing from .env")

    if url.startswith("postgresql://"):
        url = url.replace(
            "postgresql://",
            "postgresql+psycopg://",
            1
        )

    return url


LOCAL_URL = get_database_url("LOCAL_DATABASE_URL")
NEON_URL = get_database_url("DATABASE_URL")

TABLES = [
    "customers",
    "orders",
    "tickets",
    "escalations"
]

source_engine = create_engine(LOCAL_URL, pool_pre_ping=True)
target_engine = create_engine(NEON_URL, pool_pre_ping=True)

try:
    source_metadata = MetaData()
    target_metadata = MetaData()

    source_metadata.reflect(bind=source_engine)
    target_metadata.reflect(bind=target_engine)

    with source_engine.connect() as source:
        # Verify source and destination tables
        for name in TABLES:
            if name not in source_metadata.tables:
                raise ValueError(f"Source table missing: {name}")

            if name not in target_metadata.tables:
                raise ValueError(f"Neon table missing: {name}")

    with target_engine.begin() as target:
        # Prevent accidental duplicate migration
        for name in TABLES:
            table = target_metadata.tables[name]
            existing = target.execute(
                select(table).limit(1)
            ).first()

            if existing:
                raise RuntimeError(
                    f"Neon table '{name}' is not empty. "
                    "Migration stopped."
                )

        # Copy records in foreign-key dependency order
        with source_engine.connect() as source:
            for name in TABLES:
                source_table = source_metadata.tables[name]
                target_table = target_metadata.tables[name]

                records = source.execute(
                    select(source_table)
                ).mappings().all()

                if records:
                    target.execute(
                        target_table.insert(),
                        [dict(record) for record in records]
                    )

                print(f"{name}: {len(records)} records copied")

        # Reset PostgreSQL auto-increment sequences
        for name in TABLES:
            target.execute(text(f"""
                SELECT setval(
                    pg_get_serial_sequence('public.{name}', 'id'),
                    COALESCE(MAX(id), 1),
                    MAX(id) IS NOT NULL
                )
                FROM public.{name}
            """))

    print("\nMigration completed successfully!")

except Exception as error:
    print("\nMigration failed:", error)
    raise

finally:
    source_engine.dispose()
    target_engine.dispose()
