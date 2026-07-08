import requests
from bs4 import BeautifulSoup

url="https://quotes.toscrape.com"
response=requests.get(url,timeout=10)

if response.status_code==200:
    soup=BeautifulSoup(response.text,"html.parser")
    quotes=soup.find_all("span",class_="text")
    print("Quotes from website:\n")
    for i,q in enumerate(quotes,1):
        print(f"{i}. {q.get_text()}")
else:
    print("Failed to fetch website.")
