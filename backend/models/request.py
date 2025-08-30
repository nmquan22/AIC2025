from pydantic import BaseModel

class SearchRequest(BaseModel):
    text: str
    top_k: int = 100
