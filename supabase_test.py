import os
import requests
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

BUCKET = "Nasir24UG00214"

headers = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}"
}


# =========================
# UPLOAD img1.jpeg
# =========================

with open("img1.jpeg", "rb") as file:
    response = requests.post(
        f"{SUPABASE_URL}/storage/v1/object/{BUCKET}/fresh_img1.jpeg",
        headers=headers,
        files={
            "file": ("fresh_img1.jpeg", file, "image/jpeg")
        }
    )

print("IMG 1 UPLOAD:", response.status_code)
print(response.text)


# =========================
# UPLOAD img2.jpeg
# =========================

with open("img2.jpeg", "rb") as file:
    response = requests.post(
        f"{SUPABASE_URL}/storage/v1/object/{BUCKET}/fresh_img2.jpeg",
        headers=headers,
        files={
            "file": ("fresh_img2.jpeg", file, "image/jpeg")
        }
    )

print("\nIMG 2 UPLOAD:", response.status_code)
print(response.text)


# =========================
# DOWNLOAD img1.jpeg
# =========================

response = requests.get(
    f"{SUPABASE_URL}/storage/v1/object/{BUCKET}/fresh_img1.jpeg",
    headers=headers
)

print("\nIMG 1 DOWNLOAD:", response.status_code)

if response.status_code == 200:
    with open("downloaded_img1.jpeg", "wb") as file:
        file.write(response.content)
    print("Image 1 downloaded successfully.")


# =========================
# DOWNLOAD img2.jpeg
# =========================

response = requests.get(
    f"{SUPABASE_URL}/storage/v1/object/{BUCKET}/fresh_img2.jpeg",
    headers=headers
)

print("\nIMG 2 DOWNLOAD:", response.status_code)

if response.status_code == 200:
    with open("downloaded_img2.jpeg", "wb") as file:
        file.write(response.content)
    print("Image 2 downloaded successfully.")