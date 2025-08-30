import streamlit as st
import requests
import os
import glob
from pathlib import Path
from PIL import Image
import re


# ---------------- CONFIG ----------------
API_URL = "http://127.0.0.1:8000/api/search"

# Map prefix -> local path
ROOTS = {}
for path in glob.glob("D:/AIChanllenge2025/Keyframes_*/keyframes"):
    parent = os.path.basename(os.path.dirname(path))  # Keyframes_L26a
    prefix = parent.replace("Keyframes_", "")        # -> L26a
    ROOTS[prefix] = path

def resolve_prefix(video_id: str):
    """
    Từ video_id (vd: L26_V117) -> prefix thật sự (L26a, L26b, ...)
    """
    m = re.match(r"(L\d+)_V(\d+)", video_id)
    if not m:
        return None
    base, num = m.group(1), int(m.group(2))  # base=L26, num=117

    # Ví dụ riêng cho L26
    if base == "L26":
        if   1 <= num <= 99:   return "L26a"
        elif 100 <= num <= 199: return "L26b"
        elif 200 <= num <= 299: return "L26c"
        elif 300 <= num <= 399: return "L26d"
        elif 400 <= num <= 499: return "L26e"

    # nếu base không có chia a/b/c thì trả về luôn
    return base

# ---------------- FUNCTIONS ----------------
def get_image_path(video_id: str, frame: str):
    prefix = resolve_prefix(video_id)
    if prefix not in ROOTS:
        return None
    # thêm cả video_id làm subfolder
    img_path = os.path.join(ROOTS[prefix], video_id, frame)
    return img_path if os.path.exists(img_path) else None


def search_images(query: str, top_k: int = 7):
    payload = {"text": query, "top_k": top_k}
    resp = requests.post(API_URL, json=payload)
    if resp.status_code != 200:
        st.error(f"API error: {resp.text}")
        return []
    return resp.json().get("results", [])


# ---------------- STREAMLIT UI ----------------
st.set_page_config(page_title="Image Retrieval Demo", layout="wide")

st.title("🔎 Image Retrieval UI")

query = st.text_input("Enter your search text:", "a red flower in the garden")
top_k = st.slider("Top K results", 1, 100, 7)

if st.button("Search"):
    results = search_images(query, top_k)

    if not results:
        st.warning("No results found")
    else:
        # chia thành hàng 7 cột
        cols = st.columns(7)
        for i, r in enumerate(results):
            img_path = get_image_path(r["video_id"], r["frame"])
            with cols[i % 7]:
                if img_path and os.path.exists(img_path):
                    # Sửa lại cho tương thích mọi phiên bản streamlit
                    st.image(Image.open(img_path), width=200)
                st.markdown(
                    f"**Video:** {r['video_id']}<br>"
                    f"**Frame:** {r['frame']}<br>"
                    f"**Score:** {r['score']:.4f}",
                    unsafe_allow_html=True,
                )
