from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    crypto_data = {}
    if request.method == 'POST':
        coin = request.form['coin']
        url = f"https://api.coingecko.com/api/v3/coins/{coin}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            crypto_data = {
                'name': data['name'],
                'symbol': data['symbol'],
                'price': data['market_data']['current_price']['usd'],
                'market_cap': data['market_data']['market_cap']['usd'],
                'rank': data['market_cap_rank'],
                'image': data['image']['large']
            }
        else:
            crypto_data = {'error': 'Cryptocurrency not found.'}
    return render_template('index.html', crypto_data=crypto_data)

if __name__ == '__main__':
    app.run(debug=True)
