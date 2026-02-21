from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from app.schemas import URLCreateRequest, URLCreateResponse, URLStatsResponse
from app.services import create_short_url, get_original_url, increment_click

app = FastAPI(title="URL Shortener Service")

@app.post("/shorten", response_model=URLCreateResponse)
def shorten_url(request: URLCreateRequest):
    short_url = create_short_url(request.url)
    return URLCreateResponse(short_url=short_url)

@app.get("/{short_code}")
def redirect_url(short_code: str):
    url_data = get_original_url(short_code)

    if not url_data:
        raise HTTPException(status_code=404, detail="URL not found")

    increment_click(short_code)
    return RedirectResponse(url=url_data.original_url)

@app.get("/stats/{short_code}", response_model=URLStatsResponse)
def get_stats(short_code: str):
    url_data = get_original_url(short_code)

    if not url_data:
        raise HTTPException(status_code=404, detail="URL not found")

    return URLStatsResponse(
        original_url=url_data.original_url,
        clicks=url_data.clicks
    )