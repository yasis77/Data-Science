import os, hashlib, requests

def fetch(url):
    os.makedirs("cache", exist_ok=True)
    fname = f"cache/{hashlib.md5(url.encode()).hexdigest()}.html"

    if os.path.exists(fname):
        with open(fname, "r", encoding="utf-8") as f:
            return f.read()

    res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    res.raise_for_status()

    with open(fname, "w", encoding="utf-8") as f:
        f.write(res.text)

    return res.text  
