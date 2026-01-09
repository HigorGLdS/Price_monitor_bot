# 💰 Price Monitor Bot — Selenium + Alertas

Bot de automação em **Python** para **monitoramento de preços** em e-commerces brasileiros, com suporte a **múltiplos produtos**, **retry automático**, **persistência em banco SQLite** e **alertas via Email (SMTP) e Telegram**.

Projeto desenvolvido com foco em **automação real**, **web scraping robusto** e **boas práticas de engenharia**.

---

## 🚀 Funcionalidades

- 🔍 Monitoramento automático de preços
- 🛒 Suporte a múltiplos sites:
  - Amazon
  - Mercado Livre
  - Kabum
- 🔁 Retry automático com delay exponencial
- 🧠 Scraper resiliente (seletores específicos por site)
- 💾 Histórico de preços em SQLite
- 📧 Alertas por Email (SMTP)
- 📲 Alertas via Telegram Bot
- ⚙️ Configuração por variáveis de ambiente (.env)
- 🤖 Execução headless com Selenium

---

## 🛠️ Tecnologias Utilizadas

- Python 3.10+
- Selenium
- WebDriver Manager
- SQLite
- SMTP (Gmail)
- Telegram Bot API
- dotenv
- Regex
- Chrome Headless

---

## 📁 Estrutura do Projeto

```text
price-monitor-bot/
│
├── src/
│   ├── main.py          # Ponto de entrada
│   ├── scraper.py       # Scrapers por site
│   ├── notifier.py      # Alertas SMTP e Telegram
│   ├── database.py      # Persistência SQLite
│   ├── utils.py         # Retry com delay
│   └── config.py        # Carregamento do .env
│
├── data/
│   └── prices.db        # Banco SQLite
│
├── .env                 # Variáveis de ambiente (NÃO versionado)
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Configuração do Ambiente

1️⃣ Clone o repositório
git clone https://github.com/seu-usuario/price-monitor-bot.git
cd price-monitor-bot

2️⃣ Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

3️⃣ Instale as dependências
pip install -r requirements.txt

4️⃣ Configure o arquivo .env
Crie um arquivo .env na raiz do projeto:
# Produtos
PRODUCTS_FILE=products.json

# Email (SMTP Gmail - usar senha de app)
EMAIL_USER=seu_email@gmail.com
EMAIL_PASS=sua_senha_de_app
EMAIL_TO=destinatario@gmail.com

# Telegram
TELEGRAM_TOKEN=seu_token_do_bot
TELEGRAM_CHAT_ID=seu_chat_id
⚠️ Nunca versionar o .env

▶️ Executando o Bot
python src/main.py
O bot irá:

Acessar os produtos

Coletar os preços

Salvar no banco

Enviar alertas se o preço estiver abaixo do alvo

📊 Banco de Dados

O histórico é salvo em SQLite:

Tabela prices:

id

product_name

price

created_at

🧪 Sites Suportados
Site	Status
Amazon	✅
Mercado Livre	✅
Kabum	✅

⚠️ Observações Importantes

URLs devem ser páginas de produto, não páginas de busca

Alguns sites podem bloquear scraping excessivo

Use delays e retries com moderação

👨‍💻 Higor Gabriel Lima da Silva

Projeto desenvolvido para fins de aprendizado, automação e portfólio.

Sinta-se livre para contribuir, adaptar ou evoluir 🚀