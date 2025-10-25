import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
from urllib.parse import urljoin
from pymongo import MongoClient

cookies = {
    'caexp': 'A__16',
    'PHPSESSID': 'b24l7lji6r05qahscn2ub2m8io',
    'G_ENABLED_IDPS': 'google',
    'has_accepted': '8',
    '_ga': 'GA1.1.636070369.1760694363',
    '_gcl_au': '1.1.1400294660.1760697814',
    '_hjSessionUser_2712830': 'eyJpZCI6IjNiZmIyOTE1LWZmMWYtNTRlNi1iYTcxLWU5ODNkNjk2YTc4YiIsImNyZWF0ZWQiOjE3NjA2OTQzNjMyMzMsImV4aXN0aW5nIjp0cnVlfQ==',
    '_hjSession_2712830': 'eyJpZCI6IjQxZjA1YjRkLWQyYjAtNGNmZS1hZTM4LTMxMGU1MjhhZmNjZCIsImMiOjE3NjA2OTc4MTU3OTYsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowfQ==',
    '_pin_unauth': 'dWlkPU9XUmxPRGhsWkdZdFl6YzBPQzAwWldFM0xUaG1OMk10WkRNMllqQmtNak0yTW1Gag',
    '_fbp': 'fb.1.1760697819056.918024347684920926',
    '__rtbh.uid': '%7B%22eventType%22%3A%22uid%22%2C%22id%22%3A%22null%22%2C%22expiryDate%22%3A%222026-10-17T10%3A47%3A18.115Z%22%7D',
    '__rtbh.lid': '%7B%22eventType%22%3A%22lid%22%2C%22id%22%3A%220SMBP5MX4PAIppwdbjmc%22%2C%22expiryDate%22%3A%222026-10-17T11%3A05%3A14.271Z%22%7D',
    '_ga_FKBVJRYCZZ': 'GS2.1.s1760697814$o2$g1$t1760699114$j60$l0$h0',
    'cto_bundle': 'XuBBl192MThIT2M4eXAlMkY2ajNLJTJCMnRKRUt2QUNHaXRVMXhDS3BBQzVGOEw0RjJtZWVDdUZTbFlxMVpKdkVkSHBKUGV3MHhlamNrTUJsdVNXWHg0bDlsZkZvSW9GMU5JV0pvNVJmcnR1YWoyV3JFVVp6M3VQNGZ0eFlSJTJGVGluaFlORHUlMkJ3YnlqYWZGZFFUTldOblVudzgzSG9RTkE4ZVBvRWVLWWVIWUNQR3RUQXp5USUzRA',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
    'dnt': '1',
    'priority': 'u=0, i',
    'referer': 'https://www.fashiondays.ro/g/femei-/imbracaminte',
    'sec-ch-ua': '"Chromium";v="141", "Not?A_Brand";v="8"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
    # 'cookie': 'caexp=A__16; PHPSESSID=b24l7lji6r05qahscn2ub2m8io; G_ENABLED_IDPS=google; has_accepted=8; _ga=GA1.1.636070369.1760694363; _gcl_au=1.1.1400294660.1760697814; _hjSessionUser_2712830=eyJpZCI6IjNiZmIyOTE1LWZmMWYtNTRlNi1iYTcxLWU5ODNkNjk2YTc4YiIsImNyZWF0ZWQiOjE3NjA2OTQzNjMyMzMsImV4aXN0aW5nIjp0cnVlfQ==; _hjSession_2712830=eyJpZCI6IjQxZjA1YjRkLWQyYjAtNGNmZS1hZTM4LTMxMGU1MjhhZmNjZCIsImMiOjE3NjA2OTc4MTU3OTYsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowfQ==; _pin_unauth=dWlkPU9XUmxPRGhsWkdZdFl6YzBPQzAwWldFM0xUaG1OMk10WkRNMllqQmtNak0yTW1Gag; _fbp=fb.1.1760697819056.918024347684920926; __rtbh.uid=%7B%22eventType%22%3A%22uid%22%2C%22id%22%3A%22null%22%2C%22expiryDate%22%3A%222026-10-17T10%3A47%3A18.115Z%22%7D; __rtbh.lid=%7B%22eventType%22%3A%22lid%22%2C%22id%22%3A%220SMBP5MX4PAIppwdbjmc%22%2C%22expiryDate%22%3A%222026-10-17T11%3A05%3A14.271Z%22%7D; _ga_FKBVJRYCZZ=GS2.1.s1760697814$o2$g1$t1760699114$j60$l0$h0; cto_bundle=XuBBl192MThIT2M4eXAlMkY2ajNLJTJCMnRKRUt2QUNHaXRVMXhDS3BBQzVGOEw0RjJtZWVDdUZTbFlxMVpKdkVkSHBKUGV3MHhlamNrTUJsdVNXWHg0bDlsZkZvSW9GMU5JV0pvNVJmcnR1YWoyV3JFVVp6M3VQNGZ0eFlSJTJGVGluaFlORHUlMkJ3YnlqYWZGZFFUTldOblVudzgzSG9RTkE4ZVBvRWVLWWVIWUNQR3RUQXp5USUzRA',
}

BASE_URL = "https://www.fashiondays.ro"
MAX_PAGES = 500

# MONGODB SETUP
client = MongoClient("mongodb://localhost:27017/")
db = client["fashiondays_db"]
products_collection = db["products"]
visited_collection = db["visited_pages"]
visited_collection.create_index("page_url", unique=True)
products_collection.create_index([("category_url",1), ("page_url",1)], unique=True)

session = requests.Session()
session.headers.update(headers)
session.cookies.update(cookies)

# HELPER FUNCTIONS
def request_page(url, retries=3):
   for attempt in range(retries):
        try:
             r = session.get(url, timeout=20)
             if r.status_code == 200:
                 return r
        except Exception:
             pass
        time.sleep(2)
   return None


def find_nextPage(soup, current_url):
     nextPage = soup.select_one("a.paginationNextPage, a[aria-label='Next']")
     if nextPage and nextPage.get("href"):
         return urljoin(current_url, nextPage.get("href").strip())
     return None


# SENDING REQUEST AND MAKING SOUP - MAIN_MENU
r = request_page(BASE_URL)
if not r:
  print("REQUEST FAILED")
  exit()

soup = BeautifulSoup(r.text, "lxml")
categories = []
for category in soup.select("#main-menu a[href]"):
     c_href = category.get("href")
     if not c_href or c_href.startswith("javascript"):
         continue
     Category_URL = urljoin(BASE_URL, c_href.strip())
     if "fashiondays.ro" in Category_URL and Category_URL not in categories:
          categories.append(Category_URL)

if not categories:
   print("No category links found")
   exit()

print(f"Found {len(categories)} Categories")

db = []
seen = set()

# REQUESTING CAT & MAKING SOUP
for Category_URL in categories:
    page_no = 1
    current_page = Category_URL
    all_products_in_category = []

    while True:
        visited = visited_collection.find_one({"page_url": current_page})
        if visited:
             print(f"Already visited {page_no} of {Category_URL}")
             saved = products_collection.find_one({"page_url": current_page})
             if saved and saved.get("product_urls"):
                   for product in saved["product_urls"]:
                        if product not in all_products_in_category:
                             all_products_in_category.append(product)
             next_page = saved.get("next_page") if saved else None
             if not next_page:
                 break
             current_page = next_page
             page_no += 1
             continue

        print(f"Traversing page {page_no} of {Category_URL}")

        req = request_page(current_page)
        if not req:
             print("Request failed.")
             break

        Category_soup = BeautifulSoup(req.text, "lxml")

        # GETTING PRODUCT LINKS
        Product_URLs = []
        for product in Category_soup.select("li.product-card a.campaign-item[href]"):
             p_href = product.get("href")
             if not p_href: continue
             Product_URL = urljoin(current_page, p_href.strip())
             if "fashiondays.ro" in Product_URL and Product_URL not in Product_URLs:
                 Product_URLs.append(Product_URL)

        if not Product_URLs:
             for alt_prod_selector in Category_soup.select("a[href*='/p/']"):
                 p_href = alt_prod_selector.get("href")
                 if not p_href: continue
                 Product_URL = urljoin(current_page, p_href.strip())
                 if "fashiondays.ro" in Product_URL and Product_URL not in Product_URLs:
                     Product_URLs.append(Product_URL)

        print(f"Page {page_no} of {Category_URL} has {len(Product_URLs)} products. Total Products in this Category: {len(all_products_in_category)}")
        next_page = find_nextPage(Category_soup, current_page)

        # EDGE CASES
        if next_page:
           if next_page.strip() in ("", "#") or next_page.startswith("javascript:"):
                print("Next page is Invalid. Skipping...")
                next_page = None
           elif next_page == current_page:
                print("Next page == Current page. Skipping...")
                next_page = None
        if page_no >= MAX_PAGES:
            print(f"Reached MAX_PAGES ({MAX_PAGES}) for {Category_URL}. Skipping...")
            next_page = None

        # UPDATING COLLECTION
        try:
           products_collection.update_one(
                {"category_url": Category_URL, "page_url": current_page},
                {"$set": {
                    "category_url": Category_URL,
                    "page_url": current_page,
                    "product_urls": Product_URLs,
                    "next_page": next_page
                }},
                upsert=True
           )
        except Exception as e:
            print("DB update failed for page:", current_page, "error:", e)
            break

        # MARK visited
        visited_collection.update_one(
              {"page_url": current_page},
              {"$set": {"page_url": current_page, "category_url": Category_URL}},
              upsert=True
        )

        for product in Product_URLs:
              if product not in all_products_in_category:
                   all_products_in_category.append(product)

        if not next_page:
              break
        current_page = next_page
        page_no += 1
        time.sleep(2)

    print(f"Category: {Category_URL} has {len(all_products_in_category)} products")

    for product in all_products_in_category:
          if product in seen:
              continue
          seen.add(product)
          db.append({"category_url": Category_URL, "product_url": product})

# SAVING RESULTS
if not db:
    print("Recieved no products")
else:
   df = pd.DataFrame(db)
   try:
        df.to_excel("fashiondays_products2.xlsx", index=False)
        print(f"Saved {len(db)} products to fashiondays_products2.xlsx")
   except Exception:
        print(f"SAVING FAILED")