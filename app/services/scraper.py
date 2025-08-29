# app/services/scraper.py
"""
Scraper service: Takes a URL, captures screenshot via Playwright, 
performs OCR (using Tesseract or EasyOCR), and returns text.
"""

import asyncio
from playwright.async_api import async_playwright
import pytesseract
from PIL import Image
import io

async def capture_screenshot(url: str) -> bytes:
    """Launch browser, capture screenshot, return image bytes."""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(url, timeout=60000)
        screenshot_bytes = await page.screenshot(full_page=True)
        await browser.close()
        return screenshot_bytes

def perform_ocr(image_bytes: bytes) -> str:
    """Run OCR on image bytes using Tesseract."""
    img = Image.open(io.BytesIO(image_bytes))
    text = pytesseract.image_to_string(img)
    return text.strip()

async def scrape_and_ocr(url: str) -> dict:
    """Main pipeline: Screenshot + OCR → dict with image + text."""
    screenshot = await capture_screenshot(url)
    text = perform_ocr(screenshot)
    return {"screenshot": screenshot, "text": text}
