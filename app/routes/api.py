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
        return ScrapeResponse(url=request.url, content=cached, source="cache")

    # 2. Scrape fresh
    result = await scrape_and_ocr(request.url)
    content = result["text"]

    # 3. Store in cache
    cache.set(request.url, content)

    return ScrapeResponse(url=request.url, content=content, source="live")
