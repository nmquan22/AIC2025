from pydantic import BaseModel
from typing import List

class SearchResult(BaseModel):
    video_id: str
    frame: str
    score: float

class SearchResponse(BaseModel):
    results: List[SearchResult]
