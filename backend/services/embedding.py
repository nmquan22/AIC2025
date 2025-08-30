import torch
import numpy as np
from transformers import AutoProcessor, AutoModel

MODEL_NAME = "google/siglip-base-patch16-224"

# Load processor + model
processor = AutoProcessor.from_pretrained(MODEL_NAME)
model = AutoModel.from_pretrained(MODEL_NAME)

def get_text_embedding(text: str):
    inputs = processor(text=[text], images=None, return_tensors="pt", padding=True, truncation=True)
    with torch.no_grad():
        # SigLIP có hàm này thay cho last_hidden_state
        embedding = model.get_text_features(**inputs)
    vec = embedding[0].cpu().numpy()
    return vec / np.linalg.norm(vec)
