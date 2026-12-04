from backend.tools.order_tools import get_order_details

# def test_order_lookup():

#     result = get_order_details(
#         order_number="TS1002",
#         customer_email="rishabh@gmail.com"
#     )
#     print("\nOrder Lookup Result:")
#     print(result)

#     assert result["success"] is True
#     assert result["order"]["order_number"] == "TS1001"

#     print("\nOrder lookup test passed!")



from backend.tools.order_tools import get_order_details


def test_valid_order():

    result = get_order_details(
        order_number="TS1001",
        customer_email="rishabh@gmail.com"
    )

    assert result["success"] is True
    assert result["order"]["order_number"] == "TS1001"

    print("Valid order test passed!")


def test_invalid_email():

    result = get_order_details(
        order_number="TS1001",
        customer_email="wrong@gmail.com"
    )

    assert result["success"] is False
    assert "verification failed" in result["message"].lower()

    print("Invalid email test passed!")


def test_invalid_order():

    result = get_order_details(
        order_number="TS9999",
        customer_email="rishabh@gmail.com"
    )

    assert result["success"] is False

    print("Invalid order test passed!")


def test_empty_order_number():

    result = get_order_details(
        order_number="",
        customer_email="rishabh@gmail.com"
    )

    assert result["success"] is False

    print("Empty order number test passed!")


if __name__ == "__main__":

    test_valid_order()
    test_invalid_email()
    test_invalid_order()
    test_empty_order_number()

    print("\nAll order tool tests passed!")



# if __name__ == "__main__":
#     test_order_lookup()
