from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin
import json


links=[]
url =[
    "https://english.onlinekhabar.com/",
    "https://kathmandupost.com/",
    "https://english.nepalpress.com/",
]

focus=["election","elections","party","vote","voting"]

alldata=[]


for u in url:
    try:
        response=requests.get(u, timeout=15)
        soup=BeautifulSoup(response.text,'html.parser')
        for slink in soup.find_all('a'):
            href = slink.get('href')

            if not href:
                continue

            if any(f.lower() in slink.get_text().lower() for f in focus):
                absolute_url=urljoin(u,href)
                if absolute_url.startswith(u):
                    links.append(absolute_url)
    except Exception as e:
        print(f"Error scraping site {u}: {e}")

for i,link in enumerate(links, 1):
    try:
        response = requests.get(link, timeout=15)
        soup = BeautifulSoup(response.text, 'html.parser')
        title = soup.find('title').text.strip() if soup.find('title') else 'No title'

        paras = soup.find_all('p')
        content=' '.join([p.get_text(strip=True) for p in paras])

        scraps={
            'url': link,
            'title': title,
            'content': content
            }
        alldata.append(scraps)

        with open('political_news.txt','a', encoding='utf-8') as f:
            f.write(f"{'='*80}\n")
            f.write(f"URL: {link}\n")
            f.write(f"TITLE: {title}\n")
            f.write(f"{'='*80}\n")
            f.write(f"{content}\n\n")

    except Exception as e:
        print(f"Error scraping article {link}: {e}")

with open('political_news.json','w', encoding='utf-8') as f:
    json.dump(alldata, f, indent=4, ensure_ascii=False)
