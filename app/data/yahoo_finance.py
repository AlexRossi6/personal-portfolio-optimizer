import yfinance as yf

def fetch_historical_data(tickers, start_date, end_date):
    data = {}
    for ticker in tickers:
        data[ticker] = yf.download(ticker, start=start_date, end=end_date)
    return data

def fetch_current_price(tickers):
    prices = {}
    for ticker in tickers:
        prices[ticker] = yf.Ticker(ticker).info['last_price']
    return prices

def fetch_dividends(tickers):
    dividends = {}
    for ticker in tickers:
        dividends[ticker] = yf.Ticker(ticker).dividends
    return dividends