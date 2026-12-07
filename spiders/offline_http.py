from pathlib import Path
from types import SimpleNamespace

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"

PAGES = {
    "https://www.amazon.com/Best-Sellers/zgbs": "amazon_home.html",
    "https://www.amazon.com/demo/toys": "amazon_category.html",
    "https://www.amazon.com/demo/product": "amazon_product.html",
    "https://www.ebay.com/sch/i.html?_nkw=top+selling+items&_sop=12": "ebay_search.html",
    "https://www.ebay.com/demo/product": "ebay_product.html",
}


def get(url, headers=None):
    if url not in PAGES:
        raise ValueError("Unknown offline URL: " + url)

    content = (FIXTURES / PAGES[url]).read_bytes()
    return SimpleNamespace(content=content)
