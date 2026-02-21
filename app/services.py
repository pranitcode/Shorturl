import string
import random
from app.models import URLData
from app.storage import storage

BASE_URL = "http://localhost:8000"
CODE_LENGTH = 6

def generate_short_code(length: int = CODE_LENGTH) -> str:
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

def create_short_url(original_url: str) -> str:
    while True:
        short_code = generate_short_code()
        if not storage.get(short_code):
            break

    url_data = URLData(original_url=original_url)
    storage.save(short_code, url_data)

    return f"{BASE_URL}/{short_code}"

def get_original_url(short_code: str):
    return storage.get(short_code)

def increment_click(short_code: str):
    storage.increment_click(short_code)