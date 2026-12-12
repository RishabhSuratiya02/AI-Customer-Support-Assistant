
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)

# Step 1: Request ticket creation without confirmation
response = client.post(
    "/chat/",
    json={
        "question": "I received a damaged product. Please create a support ticket.",
        "session_id": "ticket-test-001",
        "customer_email": "rishabh@gmail.com",
        "ticket_subject": "Damaged Product Received",
        "ticket_description": "I received damaged wireless headphones.",
        "ticket_priority": "high"
    }
)

print("\nStep 1: Ticket Creation Without Confirmation")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()

assert response.status_code == 200
assert data["intent"] == "ticket_create"
assert data["ticket_result"] is None

print("\nConfirmation required. Ticket not created.")

# Step 2: Confirm ticket creation
response = client.post(
    "/chat/",
    json={
        "question": "Yes, I confirm. Please create the ticket.",
        "session_id": "ticket-test-001",
        "ticket_confirmed": True
    }
)

print("\nStep 2: Ticket Creation With Confirmation")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()

assert response.status_code == 200
assert data["ticket_result"] is not None
assert data["ticket_result"]["success"] is True

print("\nTicket creation API test passed!")