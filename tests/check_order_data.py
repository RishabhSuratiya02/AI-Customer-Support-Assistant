
from backend.database.db import SessionLocal
from backend.database.models import Customer, Order

db = SessionLocal()

try:
    orders = db.query(Order).all()

    print("\nOrders in Database:")

    for order in orders:
        print(
            "Order Number:", order.order_number,
            "| Product:", order.product_name,
            "| Customer ID:", order.customer_id
        )

    customers = db.query(Customer).all()

    print("\nCustomers in Database:")

    for customer in customers:
        print(
            "Customer ID:", customer.id,
            "| Email:", customer.email
        )

finally:
    db.close()
