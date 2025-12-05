import os, time, re, logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import config

# ----------------- LOGGING SETUP -----------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("scrape.log"),
        logging.StreamHandler()
    ]
)

# ----------------- WEBDRIVER SETUP -----------------
chrome_options = Options()
chrome_options.add_argument("--headless=new")
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

# ----------------- HELPER FUNCTIONS -----------------
def expand_all():
    """Open all accordions and tabs."""
    time.sleep(2)
    buttons = driver.find_elements(By.XPATH, "//button[contains(@class,'collapsed') or contains(@aria-expanded,'false')]")
    for b in buttons:
        try:
            driver.execute_script("arguments[0].scrollIntoView(true);", b)
            b.click()
            time.sleep(0.3)
        except Exception as e:
            logging.warning(f"Could not click button: {e}")

def clean_visible_text(html):
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup.select("nav, header, footer, script, style"):
        tag.decompose()
    for tag in soup.find_all(style=lambda value: value and "display:none" in value):
        tag.decompose()
    text = soup.get_text(separator="\n")
    text = re.sub(r'\n+', '\n', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def scrape_page(url, out_dir=config.TXT_DIR):
    logging.info(f"[+] Scraping {url}")
    driver.get(url)
    time.sleep(4)
    expand_all()
    time.sleep(2)
    html = driver.page_source
    text = clean_visible_text(html)

    if not os.path.exists(out_dir):
        os.makedirs(out_dir)

    filename = url.split("/")[-1] + ".txt"
    file_path = os.path.join(out_dir, filename)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

    logging.info(f"Saved cleaned text: {file_path}")

# ----------------- MAIN -----------------
if __name__ == "__main__":
    for url in config.URLS:
        scrape_page(url)
    driver.quit()
    logging.info("All pages scraped and saved successfully.")
