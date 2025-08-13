import requests
from bs4 import BeautifulSoup
import csv

# Base URL of the site to scrape (public test site)
BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"

# Open CSV file for writing
with open("products.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Product Name", "Price", "Rating"])

    # Loop through first 5 pages (change range if you want more)
    for page in range(1, 6):
        print(f"Scraping page {page}...")
        url = BASE_URL.format(page)
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all products on the page
        products = soup.find_all("article", class_="product_pod")

        for product in products:
            # Product name
            name = product.h3.a["title"]

            # Price
            price = product.find("p", class_="price_color").text.strip()

            # Rating
            rating_class = product.find("p")["class"]
            rating = rating_class[1] if len(rating_class) > 1 else "No rating"

            writer.writerow([name, price, rating])

print("Scraping completed! Data saved to products.csv")
