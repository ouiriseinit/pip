# python src/main.py

import yfinance as yf
import pandas as pd
import requests

class TradingBot:
    def __init__(self, assets):
        self.assets = assets
        self.data_store = {}

    def get_stock_data(self, ticker):
        ticker_obj = yf.Ticker(ticker)
        return ticker_obj.history(period="1d")

    def get_crypto_data(self, ticker):
        url = f"https://min-api.cryptocompare.com/data/histohour?fsym={ticker}&tsym=USD&limit=1"
        response = requests.get(url)
        if response.status_code == 200:
            return pd.DataFrame(response.json()['Data'])
        else:
            print(f"Error fetching data for {ticker}: {response.text}")
            return None

    def fetch_market_data(self):
        data = []
        for asset in self.assets:
            if asset.startswith("BTC"):  # Assume BTC is a blockchain asset
                data.append(self.get_crypto_data(asset))
            else:  # Otherwise, assume it's a stock
                data.append(self.get_stock_data(asset))
        return data

    def store_market_data(self, data):
        for i, asset in enumerate(self.assets):
            self.data_store[asset] = data[i]

    def export_csv(self):
            # Assuming we have the market data stored in the bot.data_store dictionary
            csv_file = 'market_data.csv'

            data = []
            for asset, data_in_asset in bot.data_store.items():
                # Add metadata fields to each row
                row = {
                    'Asset': asset,
                    'Data Type': 'Stock Price' if asset.startswith('AAPL') or asset.startswith('GOOG') else 'Cryptocurrency Price',
                    'Timeframe': '1-day'
                }
                
                # Append the actual data values to the row
                for key, value in data_in_asset.items():
                    if key == 'Open':
                        row[f'{key}_Value'] = value['Close']
                    elif key == 'High' or key == 'Low':
                        row[f'{key}_Value'] = value[key]
                    else:
                        row[key] = value
                
                # Add the row to the list of data
                data.append(row)

            # Write the data to a CSV file
            columns = ['Asset', 'Data Type', 'Timeframe', 'Open_Value', 'High_Value', 'Low_Value', 'Close', 'Volume', 'Dividends', 'Stock Splits']
            df = pd.DataFrame(data, columns=columns)
            df.to_csv(csv_file, index=False)



# Example usage:
assets = ["AAPL", "GOOG", "BTCUSD"]
bot = TradingBot(assets)
market_data = bot.fetch_market_data()
bot.store_market_data(market_data)
for asset, data_in_asset in bot.data_store.items():
    print(data_in_asset.keys())
print("Market Data Stored: ./market_data.csv")
# bot.export_csv()