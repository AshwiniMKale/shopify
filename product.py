#get the data of any spotify site using products.json and convert the json data to excel sheet
import requests
import pandas as pd

# url = "https://kirrinfinch.com"
url = "https://goodfair1.myshopify.com"


headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'max-age=0',
    # 'if-none-match': '"page_cache:9784862:ProductListController:a98293f8b1a67eb6a4c994214cf0ef2d"',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'none',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
}

response = requests.get(f'{url}/products.json',  headers=headers)

print(response)

data = response.json()
products = data["products"] 

df = pd.json_normalize(products, sep="_" )

df.to_excel(f"output_good.xlsx", index=False)