import requests
from PIL import Image
from io import BytesIO
from sentence_transformers import SentenceTransformer, util

print("🧠 Loading Vision Model (CLIP)...")
# We load this once. It might take 10-20 seconds the first time you run the app.
model = SentenceTransformer('clip-ViT-B-32')

def download_image(url: str) -> Image.Image:
    try:
        # Fake header to look like a real browser
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, stream=True, timeout=10)
        response.raise_for_status()
        return Image.open(BytesIO(response.content))
    except Exception as e:
        print(f"❌ Failed to download image: {e}")
        return None

def verify_shape_match(reference_path: str, scraped_image_url: str, threshold: float = 0.75):
    # 1. Load Reference from disk
    try:
        ref_img = Image.open(reference_path)
    except FileNotFoundError:
        return "ERROR_NO_REF", 0.0

    # 2. Download Scraped Image from web
    scraped_img = download_image(scraped_image_url)
    if not scraped_img:
        return "ERROR_DOWNLOAD", 0.0

    # 3. Compare Vectors (The AI Math)
    embeddings = model.encode([ref_img, scraped_img])
    score = util.cos_sim(embeddings[0], embeddings[1]).item()

    # 4. Verdict
    if score >= threshold:
        return "PASS", score
    elif score >= (threshold - 0.1): 
        return "REVIEW", score
    else:
        return "FAIL", score