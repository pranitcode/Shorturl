from pydantic import BaseModel, HttpUrl

class URLCreateRequest(BaseModel):
    url: HttpUrl

class URLCreateResponse(BaseModel):
    short_url: str

class URLStatsResponse(BaseModel):
    original_url: str
    clicks: int