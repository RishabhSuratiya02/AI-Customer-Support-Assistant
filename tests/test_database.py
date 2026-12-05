from sqlalchemy import inspect

from backend.database.db import engine, Base
from backend.database.models import Customer, Order, Ticket, Escalation

def test_database_connection():
    try:
        with engine.connect() as connection:
            print("\nPostgreSQL connection successful!")

    except Exception as e:
        print("\nDatabase connection failed!")
        raise e


def create_tables():
    Base.metadata.create_all(bind=engine)

    inspector = inspect(engine)
    tables = inspector.get_table_names()

    print("\nAvailable database tables:")

    for table in tables:
        print(table)

    assert "customers" in tables
    assert "orders" in tables
    assert "tickets" in tables
    assert "escalations" in tables
    print("\nAll tables created successfully!")


if __name__ == "__main__":

    test_database_connection()
    create_tables()