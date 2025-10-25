import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime

def fashiondays_by_requests(url):
    dataPoints = {
        "competence_date": datetime.now().strftime("%Y-%m-%d"),
        "website_name": "FashionDays",
        "country_code": "+40",
        "currency_code": "RON",
        "store_id": None,
        "store_name": None,
        "store_address": None,
        "store_zip": None,
        "store_url": "https://www.fashiondays.ro/",
        "merchant_id": None,
        "merchant_name": "Fashion Days",
        "merchant_url": "https://www.fashiondays.ro/",
        "merchant_image": None,
        "merchant_descr": None,
        "product_code": None,
        "additional_code_1": None,
        "additional_code_1_type": None,
        "additional_code_2": None,
        "additional_code_2_type": None,
        "additional_code_3": None,
        "additional_code_3_type": None,
        "size_info": None,
        "brand": None,
        "color_info": None,
        "material_info": None,
        "variant_info": None,
        "description": None,
        "product_title": None,
        "specifications": None,
        "delivery": None,
        "in_stock": 0,
        "quantity": None,
        "category1": None,
        "category2": None,
        "category3": None,
        "category4": None,
        "category5": None,
        "category6": None,
        "category7": None,
        "category8": None,
        "category9": None,
        "category10": None,
        "full_price": None,
        "price": None,
        "ppu": None,
        "unit_type": None,
        "promotion_type": None,
        "promotion_end_date": None,
        "package_desc": None,
        "additional_tags": [],
        "additional_content": None,
        "itemurl": url,
        "main_image": None,
        "all_images": [],
    }

    cookies = {
        'PHPSESSID': 'b24l7lji6r05qahscn2ub2m8io',
        'G_ENABLED_IDPS': 'google',
        '_ga': 'GA1.1.636070369.1760694363',
        '_gcl_au': '1.1.1400294660.1760697814',
        '_hjSessionUser_2712830': 'eyJpZCI6IjNiZmIyOTE1LWZmMWYtNTRlNi1iYTcxLWU5ODNkNjk2YTc4YiIsImNyZWF0ZWQiOjE3NjA2OTQzNjMyMzMsImV4aXN0aW5nIjp0cnVlfQ==',
        '_pin_unauth': 'dWlkPU9XUmxPRGhsWkdZdFl6YzBPQzAwWldFM0xUaG1OMk10WkRNMllqQmtNak0yTW1Gag',
        '_fbp': 'fb.1.1760697819056.918024347684920926',
        'cto_bundle': '3WuVs192MThIT2M4eXAlMkY2ajNLJTJCMnRKRUt2QyUyRktUYzhxMUFtRE9MWHZPUmklMkZ2VTFDZVRPcTZZQ1RyQkJWQ2VNMXc0SkJXYmQ4V3phUHZ4TDJzR0ltS3pkOWQxTVNUZDdERk9kSDZNc2hTSXVDdk5jaFJhSTd6YVZqd29JcElsak96U1ZYZ3pBbE02bnJIOWhwbm1HWVBxeGZBOVEzbDMxV0I1UFNpRWpmam1DNlZJdyUzRA',
        '__rtbh.uid': '%7B%22eventType%22%3A%22uid%22%2C%22id%22%3A%22null%22%2C%22expiryDate%22%3A%222026-10-18T18%3A26%3A02.162Z%22%7D',
        '__rtbh.lid': '%7B%22eventType%22%3A%22lid%22%2C%22id%22%3A%220SMBP5MX4PAIppwdbjmc%22%2C%22expiryDate%22%3A%222026-10-18T18%3A26%3A02.162Z%22%7D',
        '_ga_FKBVJRYCZZ': 'GS2.1.s1760811960$o5$g0$t1760812040$j60$l0$h0',
        'has_accepted': '8',
    }

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
        'cache-control': 'max-age=0',
        'dnt': '1',
        'priority': 'u=0, i',
        'referer': 'https://www.fashiondays.ro/s/elevated-comfort-sis-fw25-w/?gtm_data=2||MerchandiseSaleEvent||Elevated%20Comfort||https:%2F%2Ffdcdn.akamaized.net%2Fb%2F622x930%2FsvS-933x1395.jpg%3Fs=UdL2KCdaGEK-||%2Fs%2Felevated-comfort-sis-fw25-w%2F||MerchandiseSaleEvent||Elevated%20Comfort',
        'sec-ch-ua': '"Chromium";v="141", "Not?A_Brand";v="8"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"macOS"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
        # 'cookie': 'PHPSESSID=b24l7lji6r05qahscn2ub2m8io; G_ENABLED_IDPS=google; _ga=GA1.1.636070369.1760694363; _gcl_au=1.1.1400294660.1760697814; _hjSessionUser_2712830=eyJpZCI6IjNiZmIyOTE1LWZmMWYtNTRlNi1iYTcxLWU5ODNkNjk2YTc4YiIsImNyZWF0ZWQiOjE3NjA2OTQzNjMyMzMsImV4aXN0aW5nIjp0cnVlfQ==; _pin_unauth=dWlkPU9XUmxPRGhsWkdZdFl6YzBPQzAwWldFM0xUaG1OMk10WkRNMllqQmtNak0yTW1Gag; _fbp=fb.1.1760697819056.918024347684920926; cto_bundle=3WuVs192MThIT2M4eXAlMkY2ajNLJTJCMnRKRUt2QyUyRktUYzhxMUFtRE9MWHZPUmklMkZ2VTFDZVRPcTZZQ1RyQkJWQ2VNMXc0SkJXYmQ4V3phUHZ4TDJzR0ltS3pkOWQxTVNUZDdERk9kSDZNc2hTSXVDdk5jaFJhSTd6YVZqd29JcElsak96U1ZYZ3pBbE02bnJIOWhwbm1HWVBxeGZBOVEzbDMxV0I1UFNpRWpmam1DNlZJdyUzRA; __rtbh.uid=%7B%22eventType%22%3A%22uid%22%2C%22id%22%3A%22null%22%2C%22expiryDate%22%3A%222026-10-18T18%3A26%3A02.162Z%22%7D; __rtbh.lid=%7B%22eventType%22%3A%22lid%22%2C%22id%22%3A%220SMBP5MX4PAIppwdbjmc%22%2C%22expiryDate%22%3A%222026-10-18T18%3A26%3A02.162Z%22%7D; _ga_FKBVJRYCZZ=GS2.1.s1760811960$o5$g0$t1760812040$j60$l0$h0; has_accepted=8',
    }

    try:
        page = requests.get(url, headers=headers, cookies=cookies, timeout=15)
    except Exception as e:
        print(f"Request failed: {e}")
        return dataPoints

    soup = BeautifulSoup(page.content, 'lxml')

    # PARSING EMBEDDED JSON
    try:
        json_ld_script = soup.find('script', {'type': 'application/ld+json'})
        if json_ld_script:
            jd = json.loads(json_ld_script.string)

        # print(json.dumps(jd, indent=4))

        if jd.get('@type') == 'Product':
            dataPoints['product_title'] = jd.get('name')
            dataPoints['description'] = jd.get('description')

            if jd.get('brand'):
                dataPoints['brand'] = jd.get('brand').get('name')

            dataPoints['main_image'] = jd.get('image')

            if jd.get('sku'):
                dataPoints['product_code'] = jd.get['sku']

            offer = jd.get('offers', {})
            dataPoints['price'] = offer.get('price')

            if 'InStock' in offer.get('availability', ''):
                dataPoints['in_stock'] = 1

            if offer.get('seller'):
                dataPoints['merchant_name'] = offer.get('seller').get('name')

    except Exception as e:
        print(f"Error parsing JSON-LD: {e}")

    # RETRY WITH HTML PARSING

    # Categories
    try:
        cat_div = soup.find('div', class_='breadcrumbs-container')
        if cat_div:
            items = cat_div.find_all('span', itemprop='itemListElement')
            for i, item in enumerate(items):
                if i >= 10:
                    break
                name_span = item.find('span', itemprop='name')
                if name_span:
                    dataPoints[f'category{i + 1}'] = name_span.get_text(strip=True)
    except Exception as e:
        pass

    # All Images
    try:
        img_list = []
        slider = soup.find('ul', id='mobile-slider')
        if slider:
            for img in slider.find_all('img', {'data-zoom-image': True}):
                img_list.append(img['data-zoom-image'])
        dataPoints['all_images'] = img_list
    except Exception as e:
        print(f"Error parsing images: {e}")

    # Full Price
    try:
        full_price_div = soup.find('span', class_='rrp-price')
        if full_price_div:
            parent_div = full_price_div.find_parent('div')
            if 'hidden' not in parent_div.get('class', []):
                price_text = full_price_div.get_text(strip=True).split(' ')[0].replace('.', '').replace(',', '.')
                dataPoints['full_price'] = price_text
            else:
                dataPoints['full_price'] = dataPoints['price']  # Not on sale
        else:
            dataPoints['full_price'] = dataPoints['price']
    except Exception as e:
        pass

    # Specs
    try:
        specs_dict = {}
        specs_div = soup.find('div', id='product_details')
        if specs_div:
            lines = [line.strip() for line in specs_div.get_text(separator='\n').split('\n') if line.strip()]
            for line in lines:
                if ':' in line:
                    key, val = line.split(':', 1)
                    if 'cod produs' not in key.lower() and 'part number key' not in key.lower():
                        specs_dict[key.strip()] = val.strip()

        if specs_dict:
            dataPoints['specifications'] = json.dumps(specs_dict, ensure_ascii=False)
            dataPoints['color_info'] = specs_dict.get('Culoare')
            material = specs_dict.get('Material')
            if not material:
                material = specs_dict.get('Exterior')
            dataPoints['material_info'] = material

    except Exception as e:
        print(f"Error parsing specifications: {e}")

    # Variant Info (Sizes)
    try:
        variant_info = []
        size_num = soup.find('div', id='sizeContainer')
        if size_num:
            for size_num in size_num.find_all('label', class_='sizeSelector'):
                size = size_num.get('value')
                stock_info = size_num.get('data-stock-info', '')
                is_disabled = 'disabled' in size_num.get('class', [])
                available_status = False if is_disabled else True

                variant_info.append({
                    "size": size,
                    "stock_info": stock_info,
                    "available": available_status
                })
        if variant_info:
            dataPoints['variant_info'] = json.dumps(variant_info, ensure_ascii=False)
    except Exception as e:
        pass

    # Delivery
    try:
        delivery_div = soup.find('div', id='page-1')
        if delivery_div:
            dataPoints['delivery'] = delivery_div.get_text(strip=True, separator=' ')
    except Exception as e:
        pass

    return dataPoints


if __name__ == "__main__":
    test_url = "https://www.fashiondays.ro/p/jacheta-bomber-cu-fermoar-femei-koton-p11603251-1/"

    print(f"Scraping product: {test_url}")
    product_db = fashiondays_by_requests(test_url)
    print(json.dumps(product_db, indent=2, ensure_ascii=False))