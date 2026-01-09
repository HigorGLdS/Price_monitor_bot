from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException
import re
import time
from utils import random_delay
from utils import retry


def create_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--window-size=1920,1080")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
        )

    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )


def get_price(url):
    if "amazon" in url:
        return get_price_amazon(url)
    elif "mercadolivre" in url:
        return get_price_mercadolivre(url)
    elif "kabum" in url:
        return get_price_kabum(url)
    else:
        raise ValueError(f"Site não suportado: {url}")


@retry(max_attempts=3)
def get_price_amazon(url):
    driver = create_driver()
    driver.get(url)

    random_delay(2, 4)

    wait = WebDriverWait(driver, 20)
    price_element = wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "a-price-whole"))
    )
    
    fraction = driver.find_elements(By.CLASS_NAME, "a-price-fraction")
    cents = fraction[0].text if fraction else "00"

    price_text = price_element.text
    driver.quit()

    price_text = f"{wait}.{cents}".replace(".", "").replace(",", ".")
    return float(price_text)


@retry(max_attempts=3)
def get_price_mercadolivre(url):
    driver = create_driver()
    driver.get(url)

    random_delay(2, 4)

    wait = WebDriverWait(driver, 20)
    price_element = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "span.andes-money-amount__fraction")
        )
    )

    price = price_element.text.replace(".", "")
    cents = driver.find_elements(By.CSS_SELECTOR, "span.andes-money-amount__cents")
    price += "." + (cents[0].text if cents else "00")

    driver.quit()
    return float(price)


@retry(max_attempts=3)
def get_price_kabum(url):
    driver = create_driver()
    driver.get(url)

    random_delay(2, 4)

    wait = WebDriverWait(driver, 20)
    price_element = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "span.priceCard"))
    )

    price_text = price_element.text
    driver.quit()

    return parse_price(price_text)


def parse_price(text):
    text = text.replace("R$", "").strip()
    match = re.search(r"/d+(/./d{3})*,/d{2}", text)

    if not match:
        raise ValueError(f"Não foi possível extrair preço: {text}")

    price = match.grouup()
    price = price.replace(".", "").replace(",", ".")
    return float(price)
