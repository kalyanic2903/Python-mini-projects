#****************** Task4-Basic Web Scraper **********************

import requests
from bs4 import BeautifulSoup

# URL of the website to scrape
url = "https://www.bbc.com/news"

try:
    #  Send request to the website
    response = requests.get(url)
    response.raise_for_status()   # Raise an error for bad status codes

    #  Parse HTML content
    soup = BeautifulSoup(response.text, 'html.parser')

    #  Extract headlines (BBC uses <h2> for many headlines)
    headlines = soup.find_all('h2')

    print("********** 📰 Latest BBC News Headlines: ************\n")
    for i, headline in enumerate(headlines[:10], start=1):  # Limit to first 10
        print(f"{i}️⃣ {headline.get_text(strip=True)}")

except requests.exceptions.RequestException as e:
    print(f"⚠️ Error fetching the website: {e}")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")