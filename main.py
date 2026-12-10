from qdrant_client import QdrantClient, models

client = QdrantClient(url="http://localhost:6333")

client.create_collection(
    collection_name="first_collection",
    vectors_config=models.VectorParams(
        size=4,
        distance=models.Distance.COSINE
    )
)

print(client.get_collections())