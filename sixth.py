import sys
import re
import requests


def download_url_and_get_all_hrefs(url):
    hrefs = []
    response = requests.get(url)
    if response.status_code == 200:
        hrefs = re.findall(r'<a\s+[^>]*?href=["\'](.*?)["\']', response.text, re.IGNORECASE)
    return hrefs


if __name__ == "__main__":
    try:
        url = sys.argv[1]
        all_hrefs = download_url_and_get_all_hrefs(url)
        for href in all_hrefs:
            print(href)
    except Exception as e:
        print(f"Program skoncil chybou: {e}")
