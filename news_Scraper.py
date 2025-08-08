import requests
from bs4 import BeautifulSoup
# Step 1: Send a GET request to the website
url = 'https://www.bbc.com/news'
headers = {'User-Agent': 'Mozilla/5.0'}
response = requests.get(url, headers=headers)
# Step 2: Parse the HTML using BeautifulSoup
soup = BeautifulSoup(response.content, 'html.parser')
# Step 3: Find all headlines (typically <h2> tags)
headlines = soup.find_all('h2')
# Step 4: Open a file to save the headlines
with open('headlines.txt', 'w', encoding='utf-8') as file:
    for index, headline in enumerate(headlines, start=1):
        text = headline.get_text(strip=True)
        file.write(f"{index}. {text}\n")

print("✅ Headlines saved to headlines.txt")