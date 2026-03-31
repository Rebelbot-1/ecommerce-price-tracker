from scraper.fetch import fetch_page
from scraper.parser import parse_products
from scraper.tracker import check_price_drop
from database.db import create_table, insert_product
from alerts.notifier import send_alert

BASE_URL = "https://www.jumia.com.ng/laptops/?page={}"

def run_scraper():
    create_table()

    for page in range(1, 3):
        html = fetch_page(BASE_URL.format(page))
        if not html:
            continue

        products = parse_products(html)

        for product in products:
            dropped, old, new = check_price_drop(product)

            if dropped:
                send_alert(f"Price drop: {product['name']} {old}->{new}")

            insert_product(product)

if __name__ == "__main__":
    run_scraper()
