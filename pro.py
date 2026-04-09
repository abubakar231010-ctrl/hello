import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.snexplores.org/all-stories"
headers = {"User-Agent": "Mozilla/5.0"}
data = []

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('div', class_='listing-item__content')

    for item in articles:
        title_tag = item.find('h3', class_='listing-item__title')
        if title_tag:
            title = title_tag.get_text(strip=True)
            link = title_tag.find('a')['href'] if title_tag.find('a') else "No Link"
            
            author_tag = item.find('span', class_='byline')
            author = author_tag.get_text(strip=True).replace('By ', '') if author_tag else "Unknown"

            data.append({
                'News Name': title,
                'Author': author,
                'Link': link
            })

df = pd.DataFrame(data)
df.to_csv('snews.csv', index=False, encoding='utf-8-sig')

print("Extraction complete! Your file 'snews.csv' is ready.")