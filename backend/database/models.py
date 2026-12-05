from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from backend.database.db import Base
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime,
    Text
)

class Customer(Base):
    __tablename__ = "customers"

    id  = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index= True, nullable= False)
    phone = Column(String(20), nullable= False)

    orders = relationship("Order", back_populates="customer")
    tickets = relationship("Ticket", back_populates="customer")
    escalations = relationship("Escalation", back_populates="customer")


class Order(Base):
    __tablename__ ="orders"

    id = Column(Integer, primary_key=True, index= True)
    order_number = Column(String(50), unique=True, nullable= False)
    product_name = Column(String(150),nullable=False)
    order_status = Column(String(50), nullable=False)
    total_amount = Column(Integer, nullable=False)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False    
    )

    customer = relationship("Customer",back_populates="orders")


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key= True, index=True)
    subject = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    status = Column(String(50), default="open", nullable=False)
    priority = Column(String(20), default="medium", nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
        )   

    customer = relationship("Customer", back_populates="tickets")



class Escalation(Base):
    __tablename__ = "escalations"

    id = Column(Integer, primary_key=True, index=True)

    reason = Column(String(250), nullable=False)

    description = Column(Text, nullable=False)

    status = Column(
        String(50),
        default="pending",
        nullable=False
    )

    priority = Column(
        String(20),
        default="medium",
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )

    customer = relationship(
        "Customer",
        back_populates="escalations"
    )


