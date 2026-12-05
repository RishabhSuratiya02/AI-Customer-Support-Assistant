
from backend.tools.escalation_tools import create_escalation,get_escalation_status


def test_create_escalation():

    result = create_escalation(
        customer_email="rishabh@gmail.com",
        reason="Customer requested human support",
        description="Customer received damaged wireless headphones and needs assistance.",
        priority="high"
    )

    print("\nCreate Escalation Result:")
    print(result)

    assert result["success"] is True
    assert result["escalation"]["status"] == "pending"

    return result["escalation"]["escalation_id"]


def test_get_escalation_status(escalation_id):

    result = get_escalation_status(
        escalation_id=escalation_id,
        customer_email="rishabh@gmail.com"
    )

    print("\nEscalation Status Result:")
    print(result)

    assert result["success"] is True
    assert result["escalation"]["status"] == "pending"

    print("\nEscalation status test passed!")


def test_invalid_customer():

    result = create_escalation(
        customer_email="wrong@gmail.com",
        reason="Human support required",
        description="Testing invalid customer.",
        priority="medium"
    )

    assert result["success"] is False

    print("Invalid customer test passed!")


def test_invalid_priority():

    result = create_escalation(
        customer_email="rishabh@gmail.com",
        reason="Product issue",
        description="Testing invalid priority.",
        priority="urgent"
    )

    assert result["success"] is False

    print("Invalid priority test passed!")


if __name__ == "__main__":

    escalation_id = test_create_escalation()

    test_get_escalation_status(escalation_id)

    test_invalid_customer()

    test_invalid_priority()

    print("\nAll escalation tests passed!")
