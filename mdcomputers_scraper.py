import sys
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

BASE_URL = "https://mdcomputers.in/"
SEARCH_URL = BASE_URL + "?route=product/search&search={}"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/138.0 Safari/537.36"
    )
}


def scrape(search_term):
    url = SEARCH_URL.format(quote_plus(search_term))

    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.select("div.product-layout")

    if not products:
        print("No products found.")
        return

    for idx, product in enumerate(products, 1):

        name_tag = product.select_one("div.caption h4 a")
        price_tag = product.select_one("p.price")
        image_tag = product.select_one("img")

        name = name_tag.get_text(strip=True) if name_tag else "N/A"
        price = (
            price_tag.get_text(" ", strip=True).replace("\n", " ")
            if price_tag else "N/A"
        )

        product_url = (
            BASE_URL + name_tag["href"]
            if name_tag and not name_tag["href"].startswith("http")
            else (name_tag["href"] if name_tag else "N/A")
        )

        image_url = (
            BASE_URL + image_tag["src"]
            if image_tag and not image_tag["src"].startswith("http")
            else (image_tag["src"] if image_tag else "N/A")
        )

        print(f"Product {idx}")
        print(f"Name  : {name}")
        print(f"Price : {price}")
        print(f"URL   : {product_url}")
        print(f"Image : {image_url}")
        print("-" * 60)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print('python mdcomputers_scraper.py "external harddrive"')
        sys.exit(1)

    scrape(" ".join(sys.argv[1:]))
