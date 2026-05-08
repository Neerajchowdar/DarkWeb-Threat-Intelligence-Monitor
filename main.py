from scraper.tor_scraper import scrape_site
from analyzer.detector import detect_threats
from elastic.push_to_es import push_data
from alerts.alert import generate_alert
import time

# ⚠️ Use safe/test site or simulated data
urls = [
    "http://exampleonion.onion",
]

def run_monitor():
    for url in urls:
        print(f"\nScanning: {url}")

        text = scrape_site(url)

        if not text:
            continue

        analysis = detect_threats(text)

        push_data(url, text, analysis)
        generate_alert(analysis)

if __name__ == "__main__":
    while True:
        run_monitor()
        time.sleep(60)