
from backend.tools.ticket_tools import (
    create_ticket,
    get_ticket_status
)


def test_create_ticket():

    result = create_ticket(
        customer_email="rishabh@gmail.com",
        subject="Damaged Product Received",
        description="I received damaged wireless headphones.",
        priority="high"
    )

    print("\nCreate Ticket Result:")
    print(result)

    assert result["success"] is True

    return result["ticket"]["ticket_id"]


def test_get_ticket_status(ticket_id):

    result = get_ticket_status(
        ticket_id=ticket_id,
        customer_email="rishabh@gmail.com"
    )

    print("\nTicket Status Result:")
    print(result)

    assert result["success"] is True
    assert result["ticket"]["status"] == "open"

    print("\nTicket status test passed!")


def test_invalid_customer():

    result = create_ticket(
        customer_email="wrong@gmail.com",
        subject="Product Issue",
        description="Testing invalid customer.",
        priority="medium"
    )

    assert result["success"] is False

    print("Invalid customer test passed!")


def test_invalid_priority():

    result = create_ticket(
        customer_email="rishabh@gmail.com",
        subject="Product Issue",
        description="Testing invalid priority.",
        priority="urgent"
    )

    assert result["success"] is False

    print("Invalid priority test passed!")


if __name__ == "__main__":

    ticket_id = test_create_ticket()

    test_get_ticket_status(ticket_id)

    test_invalid_customer()

    test_invalid_priority()

    print("\nAll ticket tool tests passed!")
