
import requests
from bs4 import BeautifulSoup
import math
import json
import time

BASE_URL = "https://www2.hm.com/en_ph/ladies/sale/view-all.html"

PRODUCTS_PER_PAGE = 36

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-PH,en;q=0.9",
    "Referer": "https://www2.hm.com/en_ph/",
}
response = requests.get(BASE_URL, headers=HEADERS, timeout=30)

print("Status:", response.status_code)
print("Headers:", dict(response.headers))
print("Response body:", response.text[:2000])
session = requests.Session()
session.headers.update(HEADERS)


def get_page_data(page=None):

    params = {"page": page} if page else {}

    response = session.get(
        BASE_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Locate the script containing productListingSectionProps
    for script in soup.find_all("script"):

        content = script.string or script.get_text()

        if content and "productListingSectionProps" in content:

            content=json.loads(content)

            return content

    raise ValueError("Product listing data not found")


def extract_products(data):

    listing = data["productListingSectionProps"]["productListingData"]

    products = []

    for item in listing["hits"]:

        product = {
            "name": item.get("title"),
            "article_code": item.get("articleCode"),
            "url": item.get("pdpUrl"),
            "image": item.get("imageProductSrc"),
            "sale_price": item.get("redPrice"),
            "regular_price": item.get("regularPrice"),
            "discount": item.get("discountPercentage"),
            "color": item.get("productColor", {}).get("colorName"),
            "sizes": [
                {
                    "size": size.get("name"),
                    "stock": size.get("stock")
                }
                for size in item.get("sizes", [])
            ]
        }

        products.append(product)

    return products


def scrape_all_pages():

    all_products = []

    # First page
    raw_data = get_page_data()

    data = (raw_data["productListingSectionProps"]["productListingData"]["hits"])

    total_hits = data["productListingSectionProps"]["productListingData"]["totalHits"]

    total_pages = math.ceil(total_hits / PRODUCTS_PER_PAGE)

    print(f"Total products: {total_hits}")
    print(f"Total pages: {total_pages}")

    all_products.extend(extract_products(data))

    # Remaining pages
    for page in range(2, total_pages + 1):

        print(f"Scraping page {page}/{total_pages}")

        raw_data = get_page_data(page)

        data = (raw_data["productListingSectionProps"]["productListingData"]["hits"])

        all_products.extend(extract_products(data))

        time.sleep(2)

    return all_products

print(scrape_all_pages())

"""
H&M PRODUCT DATA SCRAPER
========================

SOURCE:
https://www2.hm.com/en_ph/ladies/sale/view-all.html

PAGINATION:
?page=2
?page=3
?page=4
...

PRODUCT DATA STRUCTURE:
productListingSectionProps
    └── productListingData
          └── hits []

AVAILABLE PRODUCT INFORMATION:

1. GENERAL PRODUCT INFORMATION
    - locale
    - titleTag
    - title
    - articleCode
    - pdpUrl
    - brandName
    - isExternalBrand
    - category
    - ticket

2. PRODUCT DISPLAY SETTINGS
    - showFavoriteButton
    - ratio
    - useModelAsDefault
    - tileLayoutConfig.layout
    - tileLayoutConfig.imageType

3. PRODUCT IMAGES
    - imageProductSrc
    - imageProductAlt
    - imageModelSrc
    - imageModelAlt
    - galleryImages[].assetType
    - galleryImages[].url

4. PRODUCT PRICING
    - prices[].formattedPrice
    - prices[].maxPrice
    - prices[].minPrice
    - prices[].price
    - prices[].priceType
    - priceSymbol
    - regularPrice
    - redPrice
    - yellowPrice
    - normalPriceLabel
    - discountedPriceLabel
    - comparativePrice.formattedPrice
    - comparativePrice.comparativeQuantity
    - comparativePrice.quantity
    - priorPrice
    - priorPriceLabel

5. PRODUCT DISCOUNT / PROMOTIONS
    - discountPercentage
    - promotionalMarkerText
    - legalText
    - marketingMarkerType
    - marketingMarkerText
    - clubPriceLabel

6. PRODUCT COLOR INFORMATION
    - swatchesTotal
    - swatches[].hexColor
    - swatches[].colorName
    - swatches[].colorLink
    - productColor.colorName
    - productColor.colorLink
    - productColor.hexColor
    - expandSwatchesLabel
    - closeSwatchesLabel

7. PRODUCT SIZE AND STOCK
    - sizes[].sizeScaleCode
    - sizes[].sizeCode
    - sizes[].size
    - sizes[].name
    - sizes[].stock

8. VIDEO INFORMATION
    - totalVideos (listing-level property)
    - videoId
    - isPlpVideo
    - videoFallbackImage.src
    - videoFallbackImage.altText
    - videoLabels.areaTitle
    - videoLabels.playButtonText
    - videoLabels.pauseButtonText
    - videoLabels.videoLoadingText

9. PRODUCT AVAILABILITY / STATUS
    - isComingSoon
    - comingSoonLabel

10. ENERGY / OTHER DISPLAY INFORMATION
    - showEnergyButton
    - energyLabelProps

11. CAROUSEL LABELS
    - labels.carouselNextArrow
    - labels.carouselPreviousArrow

LISTING-LEVEL INFORMATION:
    - totalHits
    - totalVideos
    - hits

NOTE:
This documentation reflects the fields visible in the
provided sample hits object. Some fields may be empty,
null, or populated differently for other products.
"""
