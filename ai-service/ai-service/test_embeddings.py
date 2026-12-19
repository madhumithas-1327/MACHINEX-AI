from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Sample machinery manual passages
documents = [
    "Hydraulic pressure must be checked regularly.",
    "The hydraulic pump supplies pressure to the system.",
    "Inspect electrical connections during maintenance."
]

# Generate embeddings
embeddings = model.encode(documents)

print("Embedding Generation Successful!")

print("Number of documents:", len(documents))

print("Embedding Shape:", embeddings.shape)

print("First Embedding:")
print(embeddings[0])
