from spiders import app, ebay
from run import run
from time import perf_counter


def process_once():
    app.A_product.clear()
    ebay.ebay_product.clear()

    start = perf_counter()
    run()
    elapsed = perf_counter() - start

    if not app.A_product or not ebay.ebay_product:
        raise RuntimeError("Product extraction failed")

    return app.A_product[0], ebay.ebay_product[0], elapsed


if __name__ == "__main__":
    print("E-COMMERCE WEB SCRAPING SYSTEM")
    print("OFFLINE DEMO - Synthetic HTML data")
    print("-----------------------------------")

    amazon, ebay_title, elapsed = process_once()

    print("Amazon:", amazon)
    print("eBay:", ebay_title)
    print("Execution time: {:.3f} seconds".format(elapsed))
    print("-----------------------------------")
    print("Both spiders completed successfully.")
