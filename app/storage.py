from typing import Dict
from app.models import URLData

class InMemoryStorage:
    def __init__(self):
        self.url_mapping: Dict[str, URLData] = {}

    def save(self, short_code: str, data: URLData):
        self.url_mapping[short_code] = data

    def get(self, short_code: str):
        return self.url_mapping.get(short_code)

    def increment_click(self, short_code: str):
        if short_code in self.url_mapping:
            self.url_mapping[short_code].clicks += 1

storage = InMemoryStorage()