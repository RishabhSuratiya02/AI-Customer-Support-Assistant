from backend.agents.graph import support_graph

def test_support_graph():
    initial_state = {
        "question":"How long does a refund take?"
    }

    result = support_graph.invoke(initial_state)
    
    print("\nCustomer Question:")
    print(initial_state["question"])

    print("\nAI Answer:")
    print(result["answer"])

    print("\nSources:")
    for source in result.get("sources", []):
        print(source)

    assert result.get("answer"), "Graph did not generate an answer."

    print("\nGraph test completed successfully!")


if __name__ == "__main__":
    test_support_graph()
 