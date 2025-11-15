import yfinance as yf
import pandas as pd

tickers = ['AAPL','MSFT','GOOGL','BMO.TO','TD.TO','XIU.TO','VOO','SPY']

df = pd.DataFrame(tickers, columns=['ticker'])
df['exchange'] = df['ticker'].apply(lambda x: 'TSX' if '.TO' in x else 'US')
df['is_etf'] = df['ticker'].apply(lambda x: 1 if x in ['XIU.TO','VOO','SPY'] else 0)
df['is_stock'] = 1 - df['is_etf']
df['is_us'] = df['exchange'].apply(lambda x: 1 if x=='US' else 0)
df['is_canadian'] = 1 - df['is_us']

df.to_csv('data/all_tickers.csv', index=False)
print("all_tickers.csv generated.")
