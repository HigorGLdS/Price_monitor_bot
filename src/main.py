from scraper import get_price
from database import create_table, save_price
from notifier import send_alert
from products import PRODUCTS
from config import PRODUCT_URL, TARGET_PRICE
import time
import schedule


def run():
    print("🔄 Iniciando verificação de preços...")
    create_table()
    for product in PRODUCTS:
        try:
            price = get_price(product["url"])
            save_price(product["name"], price)

            print(f"{product['name']} -> R$ {price:.2f}")

            if price <= product["target_price"]:
                send_alert(
                    product["name"],
                    price,
                    product["target_price"]
                )

        except Exception as e:
            print(f"❌ Erro ao processar {product['name']}: {e}")

    print("✅ Verificação finalizada\n")


def main():
    # Executa imediatamente ao iniciar
    run()

    # Agenda execuções
    schedule.every(1).hours.do(run)
    # schedule.every().day.at("09:00").do(run)
    # schedule.every(30).minutes.di(run)

    print("⏲️ Schedule iniciando...")

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    run()
