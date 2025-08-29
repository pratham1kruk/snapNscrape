from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Import routers
from app.routes import api as api_routes
from app.routes import web as web_routes

def create_app() -> FastAPI:
    """
    Creates the SnapNScrape FastAPI application, serving both API and web routes.
    """
    app = FastAPI(
        title="SnapNScrape",
        description="Image-to-text scraping via Playwright and Tesseract. Use as REST API or web app.",
        version="1.0.0"
    )

    # Serve static files for any frontend assets (optional)
    app.mount("/static", StaticFiles(directory="app/static"), name="static")

    # Enable CORS for API usability with other projects/clients
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],   # For dev: allow all. Limit in prod with a list!
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Register routers
    app.include_router(api_routes.router)
    app.include_router(web_routes.router)

    return app

# App instance for use with uvicorn/gunicorn
app = create_app()
