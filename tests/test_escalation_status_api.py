
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


# Case 1: Correct Escalation ID and Email
response = client.post(
    "/chat/",
    json={
        "question": "What is the status of my escalation 3?",
        "session_id": "escalation-status-001",
        "customer_email": "rishabh@gmail.com",
        "escalation_id": 3
    }
)

print("\nCase 1: Correct Escalation ID and Email")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()

assert response.status_code == 200
assert data["escalation_result"] is not None
assert data["escalation_result"]["success"] is True

print("\nCorrect escalation status retrieved!")


# Case 2: Wrong Email
response = client.post(
    "/chat/",
    json={
        "question": "What is the status of my escalation 3?",
        "session_id": "escalation-status-002",
        "customer_email": "wrong@gmail.com",
        "escalation_id": 3
    }
)

print("\nCase 2: Wrong Email")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()

assert response.status_code == 200
assert data["escalation_result"] is None
assert "verification failed" in data["answer"].lower()

print("\nWrong email verification test passed!")


# Case 3: Missing Escalation ID
response = client.post(
    "/chat/",
    json={
        "question": "What is the status of my escalation?",
        "session_id": "escalation-status-003",
        "customer_email": "rishabh@gmail.com"
    }
)

print("\nCase 3: Missing Escalation ID")
print("Status Code:", response.status_code)
print("Response:", response.json())

data = response.json()

assert response.status_code == 200
assert data["escalation_result"] is None

print("\nMissing escalation ID test passed!")

print("\nAll Escalation Status API tests passed!")
