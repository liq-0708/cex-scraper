# CeX(MY) Scraper

An asynchronous Python web scraper script to extract product names and prices from `my.webuy.com` search results.

## Features
- Uses asynchronous Playwright for headless browser automation.
- Integrates `playwright-stealth` to bypass basic anti-bot detection.
- Blocks image resources from loading to improve processing speed.
- Automatically handles pagination, extracts all search results, and exports them to a local CSV file.

## Installation
1. Ensure Python 3.7 or higher is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Install the required Chromium browser for Playwright:
   ```bash
   playwright install chromium
   ```

## Usage
Run the following command in your terminal:
```bash
python main.py
```
Enter the product name you want to search when prompted and press Enter. Once completed, a CSV file containing the scraped data will be generated in the script's directory.
```
