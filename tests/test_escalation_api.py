
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


response = client.post(
    "/chat/",
    json={
        "question": "I want to escalate my issue to a human support agent.",
        "session_id": "escalation-test-001",
        "customer_email": "rishabh@gmail.com",
        "escalation_reason": "Issue not resolved",
        "escalation_description": "My damaged product issue has not been resolved. I need human assistance.",
        "escalation_priority": "high"
    }
)

print("\nStep 1: Escalation Without Confirmation")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()

assert response.status_code == 200
assert data["intent"] == "escalation"
assert data["escalation_result"] is None

print("\nConfirmation required. Escalation not created!")


response = client.post(
    "/chat/",
    json={
        "question": "Yes, I confirm. Please escalate my issue.",
        "session_id": "escalation-test-001",
        "escalation_confirmed": True
    }
)

print("\nStep 2: Escalation With Confirmation")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()

assert response.status_code == 200
assert data["intent"] == "escalation"
assert data["escalation_result"] is not None
assert data["escalation_result"]["success"] is True

print("\nEscalation creation API test passed!")
