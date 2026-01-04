import requests
from bs4 import BeautifulSoup

def crawl_web(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"
        "AppleWebKit/537.36 (KHTML, like Gecko)"
        "Chrome/44.0.2403.157 Safari/537.36"
    }

    r = requests.get(url, headers=headers, timeout=15)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, 'html.parser')

    for tag in soup(["script", "style", "nonscript"]):
        tag.decompose()
    
    text = soup.get_text(separator="")
    text = " ".join(text.split())

    return text

if __name__ == "__main__":
    url = "https://en.wikipedia.org/wiki/Kecerdasan_buatan";
    url = "https://www.bbc.com/indonesia/articles"
    content = crawl_web(url)
    print(content[:500]) # tes output

    print("PANJANG TEKS:", len(content))
    print("PREVIEW:")
    print(content[:500])