# Image Retrieval Project

A demo project for content-based image retrieval using **text query → embeddings → Milvus vector search → Streamlit frontend**.

---

## Project Structure

```
backend/
│  milvus-data.py      # Load FAISS index & insert into Milvus
│  services/           # Embedding service
│  core/               # Milvus connection
│  api/                # FastAPI routes
│  models/             # Pydantic request/response models
frontend/
│  app.py              # Streamlit UI
data/
│  Keyframes_*         # Local keyframe folders (ignored in Git)
merged_faiss.index     # FAISS index file (ignored)
merged_index.json      # Metadata mapping (ignored)
```

---

## Requirements

* Python ≥ 3.9
* `torch`
* `transformers`
* `pymilvus`
* `streamlit`
* `fastapi`
* `uvicorn`
* `Pillow`
* `requests`

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

### Backend

1. Start Milvus (127.0.0.1:19530)
2. get faiss index(merged_faiss.index and merged_index.json) from drive link 

```bash
https://drive.google.com/drive/folders/1tmpRm-_tzGfABWwh7rhc40xcLr9Jk4Ay?usp=drive_link
```
3. Load FAISS index into Milvus:

```bash
cd backend
docker-compose up -d
python milvus-data.py
```

4. Start FastAPI server:

```bash
cd backend
uvicorn main:app --reload
```

### Frontend

Run Streamlit app:

```bash
cd frontend
streamlit run app.py
```

Open browser at `http://localhost:8501`.

* Enter text query
* Choose top-K results
* Images from local folders will display in a grid with video\_id, frame, and similarity score
* path of frames i put in D:/AIChanllenge and extract all zip of format 
```
Keyframes_L21/keyframes/L21_V001/...
```
* you can modify in 
```bash
ROOTS = {}
for path in glob.glob("D:/AIChanllenge2025/Keyframes_*/keyframes"):
    parent = os.path.basename(os.path.dirname(path))  # Keyframes_L26a
    prefix = parent.replace("Keyframes_", "")        # -> L26a
    ROOTS[prefix] = path
```

---

## Notes

* **Keyframe folders** must follow naming convention:

```
Keyframes_L26a/keyframes/L26_V001/...
Keyframes_L26b/keyframes/L26_V100/...
```

* `video_id` mapping to folder is automatically handled in `frontend/app.py`.
* Query embedding is generated via `google/siglip-base-patch16-224` (CPU/GPU).

---


