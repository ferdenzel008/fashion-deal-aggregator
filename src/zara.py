import requests
import json

url = "https://www.zara.com/ph/en/category/2419737/products?ajax=true"

headers = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 16; Pixel 10) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Mobile Safari/537.36",
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.zara.com/ph/en/woman-special-prices-l1314.html?v1=2419737",
}

response = requests.get(url, headers=headers, timeout=30)

print("Status code:", response.status_code)

response.raise_for_status()

data = response.json()

print(json.dumps(data, indent=2, ensure_ascii=False))