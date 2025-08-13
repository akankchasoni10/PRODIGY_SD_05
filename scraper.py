import requests
from bs4 import BeautifulSoup
import csv

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

all_products = []

# Loop through pages 1 to 50 (the site has 50 pages)
for page in range(1, 51):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    products = soup.find_all("article", class_="product_pod")

    if not products:  # Stop if no products found
        break

    for product in products:
        name = product.h3.a["title"]
        price = product.find("p", class_="price_color").get_text(strip=True).replace("Â", "")
        rating_class = product.find("p")["class"]
        rating = rating_class[1] if len(rating_class) > 1 else "No rating"

        all_products.append([name, price, rating])

# Save to CSV
with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Product Name", "Price", "Rating"])
    writer.writerows(all_products)

print(f"✅ Scraped {len(all_products)} products and saved to products.csv")

