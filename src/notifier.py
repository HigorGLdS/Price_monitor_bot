import smtplib
import os
import requests
from dotenv import load_dotenv
from email.mime.text import MIMEText
from config import EMAIL_USER, EMAIL_PASS, EMAIL_TO


load_dotenv()


# ===== FLAGS =====
EMAIL_ENABLED = os.getenv("EMAIL_ENABLED", "false").lower() == "true"
TELEGRAM_ENABLED = os.getenv("TELEGRAM_ENABLED", "false").lower() == "true"

# ===== EMAIL CONFIG =====
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
EMAIL_TO = os.getenv("EMAIL_TO")

# ===== TELEGRAM CONFIG =====
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def send_alert(product_name, price, target_price):
    """
    Dispara alerta por EMAIL e/ou TELEGRAM
    conforme configuração no .env
    """

    message_text = (
        f"🚨 ALERTA DE PREÇO 🚨\n\n"
        f"Produto: {product_name}\n"
        f"Preço atual: R$ {price:.2f}\n"
        f"Preço alvo: R$ {target_price:.2f}\n"
    )

    if EMAIL_ENABLED:
        send_email(message_text)

    if TELEGRAM_ENABLED:
        send_telegram(message_text)


# ================= EMAIL =================

def send_email(message):
    if not all([EMAIL_USER, EMAIL_PASS, EMAIL_TO]):
        print("⚠️ Configuração de email incompleta")
        return

    msg = MIMEText(message)
    msg["Subject"] = "📉 Alerta de Preço"
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_USER, EMAIL_PASS)
            server.send_message(msg)
            print("📧 Email enviado com sucesso")
    except Exception as e:
        print(f"❌ Erro ao enviar email: {e}")


# ================= TELEGRAM =================

def send_telegram(message):
    if not all([TELEGRAM_TOKEN, TELEGRAM_CHAT_ID]):
        print("⚠️ Configuração de Telegram incompleta")
        return

    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message
    }

    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        print("📲 Telegram enviado com sucesso")
    except Exception as e:
        print(f"❌ Erro ao enviar Telegram: {e}")
