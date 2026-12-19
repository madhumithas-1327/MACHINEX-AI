print("Starting embedding test...", flush=True)

from sentence_transformers import SentenceTransformer

print("Loading model...", flush=True)

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Model loaded successfully!", flush=True)

documents = [
    "Hydraulic pressure must be checked regularly.",
    "The hydraulic pump supplies pressure.",
    "Inspect electrical connections."
]

embeddings = model.encode(documents)

print("Embedding Generation Successful!")
print("Shape:", embeddings.shape)
