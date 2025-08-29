FROM python:3.11-slim

# Avoid interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Install system dependencies for Tesseract, Playwright, browsers
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        tesseract-ocr \
        libglib2.0-0 \
        libgdk-pixbuf-2.0-0 \    
        libnss3 \
        libatk1.0-0 \
        libatk-bridge2.0-0 \
        libcups2 \
        libgtk-3-0 \
        libxcomposite1 \
        libxdamage1 \
        libxrandr2 \
        libgbm1 \
        libpango-1.0-0 \
        libcairo2 \
        fonts-liberation \
        libasound2 \
        libxss1 \
        libxtst6 \
        lsb-release \
        wget \
        xvfb \
    && rm -rf /var/lib/apt/lists/*

# Ensure pip is up-to-date
RUN pip install --upgrade pip

# Install Playwright and browsers
RUN pip install playwright && playwright install chromium

# App code and requirements
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . /snapNscrape
WORKDIR /snapNscrape

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
