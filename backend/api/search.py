from fastapi import APIRouter
from models.request import SearchRequest
from models.response import SearchResponse, SearchResult
from services.embedding import get_text_embedding
from core.milvus import get_milvus_collection

router = APIRouter()

@router.post("/search", response_model=SearchResponse)
def search_images(req: SearchRequest):
    collection = get_milvus_collection()

    embedding = get_text_embedding(req.text)

    search_params = {"metric_type": "IP", "params": {}}
    results = collection.search(
        data=[embedding.tolist()],
        anns_field="embedding",
        param=search_params,
        limit=req.top_k,
        output_fields=["video_id", "frame"]
    )

    hits = results[0]
    response = [
        SearchResult(
            video_id=hit.entity.get("video_id"),
            frame=hit.entity.get("frame"),
            score=float(hit.distance)
        )
        for hit in hits
    ]
    return SearchResponse(results=response)
