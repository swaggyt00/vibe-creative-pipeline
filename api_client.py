import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("VIBE_API_TOKEN")
BASE_URL = "https://lk.vibemarketolog.ru/api/agent"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}


def generate_image(prompt: str, model: str = "z-image", aspect_ratio: str = "1:1") -> dict:
    payload = {
        "type": "image",
        "model": model,
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "strict": True
    }

    r = requests.post(f"{BASE_URL}/generate", headers=headers, json=payload)
    r.raise_for_status()
    data = r.json()

    generation_id = data.get("generation_id")
    if not generation_id:
        raise Exception(f"Не получили generation_id: {data}")

    print(f"  → Генерация запущена (ID: {generation_id})")

    for _ in range(30):
        time.sleep(2)
        status_r = requests.get(f"{BASE_URL}/generation/{generation_id}/status", headers=headers)
        status_data = status_r.json()
        status = status_data.get("status")

        if status == "complete":
            return {
                "generation_id": generation_id,
                "url": status_data.get("result_url") or status_data.get("display_url"),
                "cost": status_data.get("cost"),
                "raw": status_data
            }
        elif status in ("failed", "error"):
            raise Exception(f"Ошибка генерации: {status_data}")

    raise Exception("Таймаут ожидания генерации")


def generate_ad_texts(url: str = None, utp: str = None) -> dict:
    payload = {}
    if url:
        payload["url"] = url
    if utp:
        payload["utp"] = utp

    if not payload:
        raise ValueError("Нужно передать url или utp")

    r = requests.post(f"{BASE_URL}/direct/ads-generate", headers=headers, json=payload)
    r.raise_for_status()
    return r.json()