
from backend.agents.support_agent import generate_response


test_questions = [
    "How long does a refund take?",
    "Can I cancel my order after placing it?",
    "How many days does delivery take?",
    "Is my headphone covered under warranty?",
    "Does TechStore provide free international shipping?"
]


for question in test_questions:

    print("\n" + "=" * 60)

    print("\nCustomer Question:")
    print(question)

    result = generate_response(question)

    print("\nAI Support Assistant Response:")
    print(result["answer"])

    print("\nSources:")

    for source in result["sources"]:
        print("Filename:", source["filename"])
        print("Page:", source["page"])
