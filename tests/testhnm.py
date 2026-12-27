
from playwright.sync_api import sync_playwright
import json
import math
import time

BASE_URL = "https://www2.hm.com/en_ph/ladies/sale/view-all.html"

PRODUCTS_PER_PAGE = 36


def extract_json_from_script(script_content):
    """
    Extract productListingSectionProps from a script.
    Supports both standalone JSON and JavaScript assignments.
    """

    # Try parsing the entire script as JSON first
    try:
        parsed = json.loads(script_content)

        if "productListingSectionProps" in parsed:
            return parsed

    except (json.JSONDecodeError, TypeError):
        pass

    # Locate the productListingSectionProps object
    marker = "productListingSectionProps"
    marker_index = script_content.find(marker)

    if marker_index == -1:
        return None

    start = script_content.find("{", marker_index)

    if start == -1:
        return None

    # Extract balanced JSON object
    depth = 0
    in_string = False
    escaped = False

    for i in range(start, len(script_content)):
        char = script_content[i]

        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False

        else:
            if char == '"':
                in_string = True
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1

                if depth == 0:
                    json_string = script_content[start:i + 1]

                    try:
                        return {
                            "productListingSectionProps": json.loads(json_string)
                        }
                    except json.JSONDecodeError:
                        return None

    return None


def get_page_data(page, page_number=None):

    url = BASE_URL

    if page_number:
        url = f"{BASE_URL}?page={page_number}"

    print(f"Opening: {url}")

    response = page.goto(
        url,
        wait_until="domcontentloaded",
        timeout=60000
    )

    print("HTTP Status:", response.status if response else None)

    page.wait_for_timeout(5000)

    # Get script contents from the rendered page
    scripts = page.locator("script").all_text_contents()

    for script_content in scripts:

        if "productListingSectionProps" not in script_content:
            continue

        data = extract_json_from_script(script_content)

        if data:
            return data

    raise ValueError(
        "Product listing data not found. "
        "Check whether the page loaded successfully."
    )


def extract_products(data):

    listing = data["productListingSectionProps"]["productListingData"]

    products = []

    for item in listing.get("hits", []):

        product_color = item.get("productColor") or {}

        product = {
            "name": item.get("title"),
            "article_code": item.get("articleCode"),
            "url": item.get("pdpUrl"),
            "image": item.get("imageProductSrc"),
            "sale_price": item.get("redPrice"),
            "regular_price": item.get("regularPrice"),
            "discount": item.get("discountPercentage"),
            "color": product_color.get("colorName"),

            "sizes": [
                {
                    "size": size.get("name"),
                    "stock": size.get("stock")
                }
                for size in (item.get("sizes") or [])
            ]
        }

        products.append(product)

    return products


def scrape_all_pages(page):

    all_products = []

    # First page
    raw_data = get_page_data(page)

    listing = raw_data[
        "productListingSectionProps"
    ]["productListingData"]

    total_hits = listing.get("totalHits", 0)

    total_pages = math.ceil(total_hits / PRODUCTS_PER_PAGE)

    print(f"\nTotal products: {total_hits}")
    print(f"Total pages: {total_pages}")

    all_products.extend(extract_products(raw_data))

    # Remaining pages
    for page_number in range(2, 3 + 1): ## edit 3 to total_pages

        print(f"\nScraping page {page_number}/{total_pages}")

        raw_data = get_page_data(page, page_number)

        products = extract_products(raw_data)

        all_products.extend(products)

        print(f"Products collected: {len(all_products)}")

        time.sleep(2)

    return all_products


# MAIN
with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False
    )

    context = browser.new_context(
        locale="en-PH",
        viewport={"width": 1920, "height": 1080}
    )

    page = context.new_page()

    try:

        products = scrape_all_pages(page)

        print(f"\nTotal extracted products: {len(products)}")

        # Save results
        with open("hm_sale_products.json", "w", encoding="utf-8") as file:
            json.dump(
                products,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("Saved to hm_sale_products.json")

    except Exception as e:

        print("Scraping error:", e)

    finally:

        browser.close()
