# E-Commerce Web Scraping & Multithreading System

A Python-based web scraping project originally developed in 2020 to extract product information from Amazon and eBay using concurrent execution.

## Original Development

I originally designed and developed this project by hand in 2020, without AI-assisted coding tools.

Unlike framework-based scraping projects, I implemented the data extraction pipeline using Python, Requests, lxml, XPath and multithreading, without relying on the Scrapy framework.

## Original Features

- Amazon and eBay product title extraction.
- HTTP requests using the Requests library.
- HTML parsing with lxml.
- XPath-based data extraction.
- URL resolution and multi-page navigation.
- Concurrent execution using Python threads.
- Execution time measurement.
- Repeated data collection.

## Technologies

| Technology | Purpose |
| --- | --- |
| Python | Core programming language |
| Requests | Original HTTP communication |
| lxml | HTML parsing |
| XPath | Data extraction |
| urllib.parse | URL resolution |
| Threading | Concurrent execution |
| unittest | Automated testing |

## Architecture

```mermaid
flowchart TD
    A[Processor] --> B[Thread Manager]
    B --> C[Amazon Spider]
    B --> D[eBay Spider]
    C --> E[XPath Extraction]
    D --> F[XPath Extraction]
    E --> G[Console Results]
    F --> G
```

## Restoration in 2026

I used AI assistance to restore the original project for modern portfolio presentation.

The restoration preserves the original XPath expressions, navigation logic and multithreading architecture.

Changes include:

- Removal of historical session cookies and exclusion of private configuration files.
- Replacement of live HTTP requests with synthetic local HTML fixtures.
- Controlled offline execution.
- Automated tests.
- Dependency management and documentation.

## Run the Offline Demo

Tested with Python 3.8 on Windows.

```powershell
py -3.8 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe processor.py
```

### Example Output

```text
E-COMMERCE WEB SCRAPING SYSTEM
OFFLINE DEMO - Synthetic HTML data
-----------------------------------
Amazon: Demo Wireless Headphones
eBay: Demo Wireless Keyboard
-----------------------------------
Both spiders completed successfully.
```

## Automated Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Three automated tests verify product extraction, repeated execution and rejection of unknown URLs.

## Project Scope

This repository is an educational and historical portfolio project.

The restored version operates entirely offline using synthetic HTML fixtures. It does not send requests to Amazon or eBay and is not affiliated with either platform.
