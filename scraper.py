import requests
from bs4 import BeautifulSoup


def scrape_website(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return None

    soup = BeautifulSoup(response.text, "html.parser")

    paragraphs = soup.find_all("p")

    text = ""

    for paragraph in paragraphs:
        text += paragraph.get_text() + "\n"

    return text