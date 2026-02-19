import requests
from flask import Flask
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route("/")
def home():
    url = "https://alanchand.com/currencies-price/usd"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    price_element = soup.select_one("span.fw-bold.text-success.fs-5")
    
    if price_element:
        price = price_element.text.strip()
    else:
        price = "price is not found"

    return f"<h1>USD price</h1><h2>{price}</h2>"

if __name__ == "__main__":
    app.run()