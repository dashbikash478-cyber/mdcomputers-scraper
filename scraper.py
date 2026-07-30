import requests
from bs4 import BeautifulSoup

search = "external harddrive"

url = f"https://mdcomputers.in/?route=product/search&search={search}"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

products = soup.select(".product-layout")

for product in products:
    name = product.select_one(".caption h4")
    price = product.select_one(".price")

    if name:
        print("Product:", name.get_text(strip=True))

    if price:
        print("Price:", price.get_text(" ", strip=True))

    print("-" * 50)
