from backend.agents.support_agent import generate_response

# question = "Does TechStore provide free international shipping?"
question = "How long does a refund take?"

# answer = generate_response(question)
# print("\nCustomer Question:")
# print(question)

# print("\nAI Support Assistant Response:")
# print(answer)

result = generate_response(question)

print("\nAI Support Assistant Response:")
print(result["answer"])

print("\nSources:")

for source in result["sources"]:
    print("Filename:", source["filename"])
    print("Page:", source["page"])