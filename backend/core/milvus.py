from pymilvus import connections, Collection

COLLECTION_NAME = "images"

def get_milvus_collection():
    connections.connect("default", host="127.0.0.1", port="19530")
    collection = Collection(COLLECTION_NAME)
    collection.load()   # <-- phải load trước khi search
    return collection
