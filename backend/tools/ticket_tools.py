from backend.database.db import SessionLocal
from backend.database.models import Customer, Ticket

def create_ticket(customer_email: str, subject:str, description: str, priority: str = "medium"):

    if not customer_email or not customer_email.strip():
        return {
            "success" : False,
            "message" : "Customer email is required."
        }
    if not subject or not subject.strip():
        return {
            "success" : False,
            "message" : "Ticket subject is required."
        }
    if not description or not description.strip():
        return {
            "success" : False,
            "message" : "Ticket Description is required."
        }
    priority = priority.strip().lower()

    if priority not in["low", "medium", "high"]:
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

        ticket = Ticket(
            subject = subject.strip(),
            description = description.strip(),
            priority = priority,
            status = "open",
            customer_id = customer.id
        )

        db.add(ticket)
        db.commit()
        db.refresh(ticket)
        
        return {
            "success": True,
            "message": "Support ticket created successfully.",
            "ticket": {
                "ticket_id": ticket.id,
                "subject": ticket.subject,
                "status": ticket.status,
                "priority": ticket.priority,
                "created_at": (
                    ticket.created_at.isoformat()
                    if ticket.created_at else None
                )
            }
        }
    
    except Exception:
        db.rollback()
        raise
    
    finally:
        db.close()

def get_ticket_status(ticket_id: int, customer_email: str):

    if not isinstance(ticket_id, int) or isinstance(ticket_id, bool) or ticket_id <=0:
        return {
            "success": False,
            "message": "A valid ticket ID is required."
        }

    if not customer_email or not customer_email.strip():
        return {
            "success": False,
            "message": "Customer email is required."
        }
    db = SessionLocal()

    try:

        ticket = db.query(Ticket).filter(
            Ticket.id == ticket_id
        ).first()

        if not ticket:
            return {
                "success": False,
                "message": "Ticket not found."
            }

        customer = db.query(Customer).filter(
            Customer.id == ticket.customer_id,
            Customer.email == customer_email.strip().lower()
        ).first()

        if not customer:
            return {
                "success": False,
                "message": "Customer verification failed."
            }

        return {
            "success": True,
            "message": "Ticket details retrieved successfully.",
            "ticket": {
                "ticket_id": ticket.id,
                "subject": ticket.subject,
                "description": ticket.description,
                "status": ticket.status,
                "priority": ticket.priority,
                "created_at": (
                    ticket.created_at.isoformat()
                    if ticket.created_at else None
                )
            }
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
