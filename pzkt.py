import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

url = "https://www.snexplores.org/"
booksdata = []

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    
    article = soup.find_all('article')

    for i in article:
    
        h3 = i.find('h3')
        
        if h3:
            links = h3.find('a')
            if links:
                headlines = links.get_text(strip=True)
                link_href = links.get('href')
                link_fullhref = urljoin(url, link_href)
                
                author_tag = i.find('span', class_='byline')
                author = author_tag.get_text(strip=True).replace('By ', '') if author_tag else "Unknown"

                booksdata.append({
                    'News Name': headlines,
                    'Author': author,
                    'Link': link_fullhref
                })

df1 = pd.DataFrame(booksdata)
df1.to_csv('sneews.csv', index=False, encoding='utf-8')

print(f"Extraction complete! {len(booksdata)} items saved to 'snenews.csv'.")