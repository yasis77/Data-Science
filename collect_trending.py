import json, argparse
from bs4 import BeautifulSoup
from cache import fetch

def parse_article(url):
    html = fetch(url)
    soup = BeautifulSoup(html, "html.parser")
    title = soup.find("h1")
    title = title.get_text(strip=True) if title else "N/A"
    author = soup.find("span", class_="author-name")
    author = author.get_text(strip=True) if author else "N/A"
    date = soup.find("time")
    date = date.get("datetime") if date else "N/A"
    blurb = soup.find("p")
    blurb = blurb.get_text(strip=True) if blurb else "N/A"
    return {"title": title, "publication_date": date, "author": author, "blurb": blurb}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-o", "--output", required=True)
    args = parser.parse_args()

    # ✅ Use RSS feed instead of dynamic homepage
    html = fetch("https://montrealgazette.com/feed/")
    soup = BeautifulSoup(html, "xml")

    # ✅ Extract 5 article links from RSS
    links = [item.find("link").get_text() for item in soup.find_all("item")][:5]

    results = [parse_article(url) for url in links]

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"Saved {len(results)} articles to {args.output}")
