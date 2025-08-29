from fastapi import APIRouter
from app.schemas.api_model import ScrapeRequest, ScrapeResponse
from app.services.scraper import scrape_and_ocr
from app.services.cache import cache

router = APIRouter(prefix="/api", tags=["API"])

@router.post("/scrape", response_model=ScrapeResponse)
async def scrape_endpoint(request: ScrapeRequest):
    # 1. Check cache first
    cached = cache.get(request.url)
    if cached:
        # Always ensure content is a string
        if isinstance(cached, dict) and "text" in cached:
            cached_content = cached["text"]
        else:
            cached_content = str(cached)
        return ScrapeResponse(url=request.url, content=cached_content, source="cache")

    # 2. Scrape fresh
    result = await scrape_and_ocr(request.url)
    content = result["text"]

    # 3. Store in cache (store dict with 'text' for future flexibility)
    cache.set(request.url, result)

    return ScrapeResponse(url=request.url, content=content, source="live")
