import faiss
import json
from pymilvus import connections, FieldSchema, CollectionSchema, DataType, Collection
from pathlib import Path
import numpy as np 

# -------- CONFIG --------
BASE_DIR = Path(__file__).resolve().parent.parent

FAISS_INDEX_PATH = BASE_DIR / "merged_faiss.index"
MAPPING_PATH = BASE_DIR / "merged_index.json"
COLLECTION_NAME = "images"

# 1. Kết nối Milvus
connections.connect("default", host="127.0.0.1", port="19530")

# 2. Load FAISS index
print("Loading FAISS index...")
faiss_index = faiss.read_index(str(FAISS_INDEX_PATH))
vectors = faiss_index.reconstruct_n(0, faiss_index.ntotal)  # reconstruct all embeddings
print(f"Loaded {faiss_index.ntotal} vectors.")

# 3. Load metadata
with open(MAPPING_PATH, "r", encoding="utf-8") as f:
    metadata = json.load(f)

# 4. Tạo collection schema
fields = [
    FieldSchema(name="index", dtype=DataType.INT64, is_primary=True, auto_id=False),
    FieldSchema(name="video_id", dtype=DataType.VARCHAR, max_length=200),
    FieldSchema(name="frame", dtype=DataType.VARCHAR, max_length=200),
    FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=faiss_index.d),
]

schema = CollectionSchema(fields, description="Image retrieval collection")
collection = Collection(name=str(COLLECTION_NAME), schema=schema, using="default", shards_num=2)

# 5. Insert data
ids = [m["index"] for m in metadata]
video_ids = [m["video_id"] for m in metadata]
frames = [m["frame"] for m in metadata]

# Chuyển vectors thành list of list
vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)  # chuẩn hoá trước
vectors_list = vectors.tolist()

print("Inserting data into Milvus...")
BATCH_SIZE = 5000  # thử 5k hoặc 10k, tuỳ dung lượng vector

print("Inserting data into Milvus in batches...")
for i in range(0, len(ids), BATCH_SIZE):
    batch_ids = ids[i:i+BATCH_SIZE]
    batch_video_ids = video_ids[i:i+BATCH_SIZE]
    batch_frames = frames[i:i+BATCH_SIZE]
    batch_vectors = vectors_list[i:i+BATCH_SIZE]

    collection.insert([batch_ids, batch_video_ids, batch_frames, batch_vectors])
    print(f"Inserted batch {i//BATCH_SIZE + 1}")

collection.flush()

# 6. Tạo index cho vector field
index_params = {
    "metric_type": "IP",
    "index_type": "FLAT"
}
collection.create_index(field_name="embedding", index_params=index_params)

print("✅ Data imported successfully into Milvus")
