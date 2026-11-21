import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

# 1. Download the page
res = requests.get(url, timeout=10)
res.raise_for_status()          # stops with an error if the download failed
res.encoding = "utf-8"

# 2. Parse the HTML
soup = BeautifulSoup(res.text, "html.parser")

title_tag = soup.select_one("title")
if title_tag:
    print("Page title:", title_tag.get_text().strip())

# 3. Pull out each book's title and price
lines = []
for book in soup.select("article.product_pod"):
    link = book.select_one("h3 a")
    price = book.select_one("p.price_color")
    if link and price:
        title = str(link["title"])
        lines.append(f"{title} - {price.get_text()}")

print("Books found:", len(lines))
for line in lines:
    print(line)

# 4. Save the results
with open("books.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("Saved to books.txt")