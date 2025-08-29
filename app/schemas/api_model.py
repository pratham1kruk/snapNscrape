# app/schemas/api_model.py
from pydantic import BaseModel, Field, HttpUrl, field_validator
from typing import Optional,List

class OCRRequest(BaseModel):
    """
    Schema for OCR API request.
    """
    image_url: HttpUrl = Field(..., description="Publicly accessible image URL for OCR")
    language: str = Field(default="eng", description="OCR language code, e.g., eng, hin, deu")


class OCRResponse(BaseModel):
    """
    Schema for OCR API response.
    """
    text: str = Field(..., description="Extracted text from image")
    confidence: float = Field(..., description="OCR confidence score (0 to 1)")
    cached: bool = Field(default=False, description="True if response was served from cache")


class ScrapeRequest(BaseModel):
    """
    Schema for scraping API request.
    """
    url: str | HttpUrl = Field(..., description="Target webpage URL for scraping")
    selectors: Optional[List[str]] = Field(default=None, description="Optional CSS selector to narrow scraping scope")


class ScrapeResponse(BaseModel):
    """
    Schema for scraping API response.
    """
    url: str | HttpUrl = Field(..., description="Target webpage URL for scraping")
    content: str = Field(..., description="Extracted content (text/HTML)")
    source: str = Field(..., description="'cache' or 'live'")

    # Example validator in Pydantic v2 style
    @field_validator("content")
    @classmethod
    def check_not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Scraped content cannot be empty")
        return v
