from backend.database.db import SessionLocal
from backend.database.models import Customer, Order

def seed_database():

    db = SessionLocal()

    try:
        customer = db.query(Customer).filter(
            Customer.email == "abc@example.com"
        ).first()

        if customer:
            print("Sample customer already exists!")

        else:
            customer = Customer(
                name = "Rishabh Suratiya",
                email = "rishabh@gmail.com",
                phone = "9876543210"

            )
            db.add(customer)
            db.flush()
            print("Sample customer created!")

        order = db.query(Order).filter(
            Order.order_number =="TS1001"
        ).first()

        if order:
            print("Sample order already exists!")
        else:
            order = Order(
                order_number="TS1001",
                product_name="Wireless Headphones",
                order_status="Shipped",
                total_amount=2499,
                customer_id=customer.id
            )

            db.add(order)
            print("Sample order created!")

        db.commit()

        print("\nDatabase seeding completed successfully!")

        print("\nCustomer Details:")
        print("Name:", customer.name)
        print("Email:", customer.email)

        print("\nOrder Details:")
        print("Order Number:", order.order_number)
        print("Product:", order.product_name)
        print("Status:", order.order_status)
        print("Amount:", order.total_amount)

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
