
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


# Case 1: Correct Ticket ID and Email
response = client.post(
    "/chat/",
    json={
        "question": "What is the status of my ticket 6?",
        "session_id": "ticket-status-001",
        "customer_email": "rishabh@gmail.com",
        "ticket_id": 6
    }
)

print("\nCase 1: Correct Ticket ID and Email")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()

assert response.status_code == 200
assert data["intent"] == "ticket_status"
assert data["ticket_result"] is not None
assert data["ticket_result"]["success"] is True

print("\nCorrect ticket status retrieved!")


# Case 2: Wrong Email
response = client.post(
    "/chat/",
    json={
        "question": "What is the status of my ticket 6?",
        "session_id": "ticket-status-002",
        "customer_email": "wrong@gmail.com",
        "ticket_id": 6
    }
)

print("\nCase 2: Wrong Email")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()


assert response.status_code == 200
assert data["intent"] == "ticket_status"
assert data["ticket_result"] is None
assert "verification failed" in data["answer"].lower()

print("\nWrong email verification test passed!")



# Case 3: Missing Ticket ID
response = client.post(
    "/chat/",
    json={
        "question": "What is the status of my ticket?",
        "session_id": "ticket-status-003",
        "customer_email": "rishabh@gmail.com"
    }
)

print("\nCase 3: Missing Ticket ID")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()

assert response.status_code == 200
assert data["intent"] == "ticket_status"
assert data["ticket_result"] is None

print("\nMissing ticket ID test passed!")


print("\nAll Ticket Status API tests passed!")
