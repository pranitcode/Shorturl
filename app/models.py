from dataclasses import dataclass

@dataclass
class URLData:
    original_url: str
    clicks: int = 0