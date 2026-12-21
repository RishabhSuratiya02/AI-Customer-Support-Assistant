
from backend.config import DOCUMENTS_DIR
from backend.rag.document_loader import process_file
from backend.rag.text_splitter import split_documents
from backend.rag.vector_store import get_vector_store, add_documents


POLICY_FILES = [
    "cancellation_policy.pdf",
    "return_refund_policy.pdf",
    "shipping_delivery_policy.pdf",
    "warranty_policy.pdf",
]


def initialize_knowledge_base():

    vector_store = get_vector_store()

    for filename in POLICY_FILES:

        file_path = DOCUMENTS_DIR / filename

        if not file_path.is_file():
            raise FileNotFoundError(
                f"Policy document not found: {file_path}"
            )

        # Check whether this policy is already indexed
        existing = vector_store.get(
            where={"filename": filename}
        )

        if existing["ids"]:
            print(f"Already indexed: {filename}")
            continue

        # Load PDF
        documents = process_file(file_path)

        # Split into chunks
        chunks = split_documents(documents)

        # Generate embeddings and store
        total_chunks = add_documents(chunks)

        print(
            f"Indexed {filename}: {total_chunks} chunks"
        )

    print("Knowledge base initialization completed.")
