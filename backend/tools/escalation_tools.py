from backend.database.db import SessionLocal
from backend.database.models import Customer, Escalation

def create_escalation(customer_email: str, reason: str, description: str, priority: str = "medium"):

    if not customer_email or not customer_email.strip():
        return {
            "success": False,
            "message": "Customer email is required."
        }

    if not reason or not reason.strip():
        return {
            "success": False,
            "message": "Escalation reason is required."
        }
    
    if not description or not description.strip():
        return {
            "success": False,
            "message": "Description is required."
        }

    priority = priority.strip().lower()

    if priority not in ["low", "medium", "high"]:
        return {
            "success": False,
            "message": "Invalid priority. Choose low, medium, or high."
        }

    db = SessionLocal()

    try:

        customer = db.query(Customer).filter(
            Customer.email == customer_email.strip().lower()
        ).first()

        if not customer:
            return {
                "success": False,
                "message": "Customer not found. Please verify your email."
            }
        escalation = Escalation(
            reason=reason.strip(),
            description=description.strip(),
            priority=priority,
            status="pending",
            customer_id=customer.id
        )

        db.add(escalation)
        db.commit()
        db.refresh(escalation)

        return {
            "success": True,
            "message": "Your request has been forwarded to human support.",
            "escalation": {
                "escalation_id": escalation.id,
                "reason": escalation.reason,
                "status": escalation.status,
                "priority": escalation.priority,
                "created_at": (
                    escalation.created_at.isoformat()
                    if escalation.created_at else None
                )
            }
        }
    
    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

def get_escalation_status(escalation_id: int,customer_email: str):
     
    if (
        not isinstance(escalation_id, int)
        or isinstance(escalation_id, bool)
        or escalation_id <= 0
    ):
        return {
            "success": False,
            "message": "A valid escalation ID is required."
        }

    if not customer_email or not customer_email.strip():
        return {
            "success": False,
            "message": "Customer email is required."
        }

    db = SessionLocal()

    try:
        escalation = db.query(Escalation).filter(
            Escalation.id == escalation_id
        ).first()

        if not escalation:
            return {
                "success": False,
                "message": "Escalation request not found."
            }

        customer = db.query(Customer).filter(
            Customer.id == escalation.customer_id,
            Customer.email == customer_email.strip().lower()
        ).first()

        if not customer:
            return {
                "success": False,
                "message": "Customer verification failed."
            }

        return {
            "success": True,
            "message": "Escalation details retrieved successfully.",
            "escalation": {
                "escalation_id": escalation.id,
                "reason": escalation.reason,
                "description": escalation.description,
                "status": escalation.status,
                "priority": escalation.priority,
                "created_at": (
                    escalation.created_at.isoformat()
                    if escalation.created_at else None
                )
            }
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()