
from backend.tools.order_tools import get_order_details

result = get_order_details(
    order_number="TS1001",
    customer_email="rishabh@gmail.com"
)

print("\nDirect Order Tool Result:")
print(result)

assert result["success"] is True
assert result["order"]["order_number"] == "TS1001"

print("\nOrder tool test passed!")
