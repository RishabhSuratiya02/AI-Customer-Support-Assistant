# from backend.rag.retriever import retrieve_documents

# query = "what is the refund policy time?"

# results = retrieve_documents(query, k=2)

# print("retrieve_documents:", len(results))

# for index, document in enumerate(results, start=1):
#     print(f"\nResult {index}:")
#     print("Content:", document.page_content[:500])
#     print("Page:", document.metadata.get("page_number"))
#     print("Filename:", document.metadata.get("filename"))



from backend.rag.retriever import retrieve_documents


def test_policy_retrieval():

    test_questions = [
        {
            "question": "Can I cancel my order?",
            "expected_file": "cancellation_policy.pdf"
        },
        {
            "question": "How many days does delivery take?",
            "expected_file": "shipping_delivery_policy.pdf"
        },
        {
            "question": "Is my headphone covered under warranty?",
            "expected_file": "warranty_policy.pdf"
        },
        {
            "question": "How long does a refund take?",
            "expected_file": "return_refund_policy.pdf"
        }
    ]

    for test_case in test_questions:

        question = test_case["question"]
        expected_file = test_case["expected_file"]

        print("\n" + "=" * 60)
        print(f"Question: {question}")

        documents = retrieve_documents(
            query=question,
            k=4
        )

        print("\nRetrieved Documents:")

        retrieved_files = set()

        for document in documents:

            filename = document.metadata.get("filename")
            page = document.metadata.get("page_number")

            retrieved_files.add(filename)

            print(f"\nFilename: {filename}")
            print(f"Page: {page}")
            print(f"Content: {document.page_content[:200]}...")

        assert documents, "No documents retrieved."

        assert expected_file in retrieved_files, (
            f"Expected {expected_file}, "
            f"but retrieved {retrieved_files}"
        )

        print(f"\nRetrieval test passed: {expected_file}")


def test_empty_query():

    try:
        retrieve_documents("")

    except ValueError:
        print("\nEmpty query validation passed!")

    else:
        raise AssertionError("Empty query should raise ValueError.")


if __name__ == "__main__":

    test_policy_retrieval()
    test_empty_query()

    print("\nAll retrieval tests passed!")
