from app.vector_store import VectorStore

store = VectorStore()

documents = [
    "Hydraulic pressure must be checked regularly.",
    "The hydraulic pump supplies pressure to the system.",
    "Inspect electrical connections during maintenance."
]

# Store documents
store.add_documents(documents)

# Save index
store.save_index()

# Search documents
query = "How does the hydraulic pump work?"

results = store.search(query)

print("\nSEARCH RESULTS:")

for result in results:

    print("\nDocument:", result["document"])

    print("Similarity:", result["similarity_score"])

# Test index loading
print("\nTesting index loading...")

new_store = VectorStore()

new_store.load_index()

print("Stored documents:", len(new_store.documents))