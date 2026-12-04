from backend.database.db import SessionLocal
from backend.database.models import Customer, Order

def get_order_details(order_number: str , customer_email: str):
    if not order_number or not order_number.strip():
        return {
            "success" : False,
            "message" : "Order number is required."
        }

    if not customer_email or not customer_email.strip():
        return {
            "success" : False,
            "message" : "Customer email is required for verification."
        }

    db = SessionLocal()
    try:
        order = db.query(Order).filter(
            Order.order_number == order_number.strip()
        ).first()

        if not order:
            return {
                "success": False,
                "message": "Order not found. Please check your order number."
            }

        customer = db.query(Customer).filter(
            Customer.id == order.customer_id,
            Customer.email == customer_email.strip().lower()
        ).first()

        if not customer:
             return {
                "success": False,
                "message": "Customer verification failed. Please check your email and order details."
            }

        return {
            "success": True,
            "message": "Order details retrieved successfully.",
            "order": {
                "order_number": order.order_number,
                "product_name": order.product_name,
                "order_status": order.order_status,
                "total_amount": float(order.total_amount),
                "customer_name": customer.name
            }
        }
    except Exception:
        db.rollback()
        raise

    finally:
        db.close()