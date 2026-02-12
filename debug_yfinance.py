import yfinance as yf

ticker = "VALE3.SA"
print(f"Baixando {ticker}...")
df = yf.download(ticker, period="1mo", progress=False)

print("\n--- Head ---")
print(df.head())

print("\n--- Columns ---")
print(df.columns)

print("\n--- Index ---")
print(df.index)

try:
    print("\n--- Adj Close ---")
    print(df['Adj Close'].head())
except Exception as e:
    print(f"\nErro ao acessar Adj Close: {e}")
