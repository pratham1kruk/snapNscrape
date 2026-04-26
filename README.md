# SnapNscrap

**Browser-powered web scraping with OCR fallback — handles dynamic, JavaScript-heavy, and bot-protected sites.**

---

## Why SnapNscrap?

Most scrapers fail on modern websites that block bots, rely on JavaScript rendering, or hide content behind dynamic layers. SnapNscrap gets around this by launching a real browser, rendering the full page, and extracting text via OCR when direct scraping isn't possible.

---

## Features

- **Smart scraping** — tries direct HTTP first, falls back to browser + OCR automatically
- **Browser automation** via Playwright for full JavaScript rendering
- **OCR extraction** via Tesseract for screenshot-based text capture
- **Redis caching** to skip redundant requests and speed up repeated queries
- **REST API** built on FastAPI
- **Web UI** for quick, no-code usage
- **DOCX export** for saving and sharing extracted content
- **Docker Compose** setup for one-command deployment

---

## How It Works

```
User submits URL
      │
      ▼
Check Redis cache ──► (hit) ──► Return cached result
      │
   (miss)
      │
      ▼
Launch Playwright browser
      │
      ▼
Render full page & capture screenshot
      │
      ▼
Tesseract OCR extracts text
      │
      ▼
Return result + cache in Redis
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI |
| Browser automation | Playwright |
| OCR | Tesseract |
| Caching | Redis |
| Containerization | Docker & Docker Compose |

---

## Project Structure

```
snapNscrape/
├── app/
│   ├── routes/        # API and web routes
│   ├── schemas/       # Request/response models
│   ├── services/      # Scraper, cache, and export logic
│   ├── templates/     # HTML templates
│   ├── static/        # Static assets
│   ├── utils/         # Logger and helpers
│   └── main.py        # App entry point
├── test/
├── docker-compose.yml
├── Dockerfile
├── Makefile
├── config.py
└── requirements.txt
```

---

## Getting Started

### Prerequisites

- Docker and Docker Compose installed

### Run with Docker

```bash
git clone https://github.com/your-username/snapNscrape.git
cd snapNscrape
make up
```

Or without Make:

```bash
docker-compose up --build
```

The app will be available at `http://localhost:8000`.

### Stop

```bash
make down
```

---

## Usage

### Web UI

Open `http://localhost:8000` in your browser, paste a URL, and view the extracted text.

### API

**POST** `/api/scrape`

```json
// Request
{
  "url": "https://example.com"
}

// Response
{
  "url": "https://example.com",
  "content": "Extracted text content...",
  "source": "ocr | direct"
}
```

---

## Export

Extracted content can be downloaded as a `.docx` file — useful for reports, documentation, or archiving.

---

## Caching

Redis stores results by URL. Repeated requests for the same URL return instantly from cache without re-scraping.

---

## Running Tests

```bash
pytest
```

---

## Roadmap

- [ ] Authentication / API keys
- [ ] PDF and CSV export formats
- [ ] Async job queue with Celery
- [ ] Proxy rotation and rate limiting

---

## Contributing

Pull requests are welcome. For significant changes, please open an issue first to discuss what you'd like to change.

---