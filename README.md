# Resumable Multi-Stage Data Pipeline (Fashion Days)

This project is a multi-stage, persistent data pipeline built to extract the entire product catalog from Fashion Days. It's designed to be resumable, meaning it can be stopped and restarted without losing progress.

## Project Stages

1.  **`crawler.py` (Stage 1):** A persistent crawler that uses MongoDB to track visited pages and build a list of all product URLs.
2.  **`parser.py` (Stage 2):** A hybrid parser that reads a product URL, scrapes 30+ data points by targeting structured JSON-LD first, and then falls back to HTML parsing.

## How to Run

1.  `pip install -r requirements.txt`
2.  Run `crawler.py` to populate the MongoDB database with product URLs.
3.  Run `parser.py` to extract the data for those products.

## Tech Stack
* Python
* Requests
* BeautifulSoup4
* MongoDB
* Pandas