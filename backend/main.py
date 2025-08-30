from fastapi import FastAPI
from api import search

app = FastAPI(title="Image Retrieval API", version="1.0")

# Register routers
app.include_router(search.router, prefix="/api", tags=["Search"])
