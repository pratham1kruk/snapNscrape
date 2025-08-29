from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.services.scraper import scrape_and_ocr
from app.services.cache import cache

router = APIRouter(tags=["Web"])
templates = Jinja2Templates(directory="app/templates")

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.post("/scrape", response_class=HTMLResponse)
async def scrape_web(request: Request, url: str = Form(...)):
    cached = cache.get(url)
    if cached:
        content, source = cached, "cache"
    else:
        result = await scrape_and_ocr(url)
        content, source = result["text"], "live"
        cache.set(url, content)

    return templates.TemplateResponse(
        "result.html",
        {"request": request, "url": url, "content": content, "source": source},
    )
