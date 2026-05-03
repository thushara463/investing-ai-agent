import pandas as pd
import requests
import yfinance as yf

print("🔍 Canadian Market Scanner Started...")

universe = ["SHOP.TO","RY.TO","SU.TO","TD.TO","BMO.TO","CNQ.TO","ENB.TO","CP.TO","CNR.TO","BCE.TO"]

results = []
for ticker in universe:
    try:
        # Price momentum (reliable method)
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=3mo&interval=1d"
        headers = {'User-Agent': 'Mozilla/5.0'}
        data = requests.get(url, headers=headers, timeout=10).json()
        closes = data['chart']['result'][0]['indicators']['quote'][0]['close']
        current_price = closes[-1]
        change_3m = (current_price / closes[0] - 1) * 100

        # Fundamentals
        stock = yf.Ticker(ticker)
        info = stock.info

        trailing_pe = info.get('trailingPE')
        forward_pe = info.get('forwardPE')
        rev_growth = info.get('revenueGrowth', 0)
        market_cap = info.get('marketCap', 0) / 1e9

        peg = round(trailing_pe / (rev_growth * 100), 2) if trailing_pe and rev_growth > 0 else None

        momentum_score = min(max(change_3m / 5, 0), 10)
        growth_score = min(rev_growth * 25, 10)
        value_score = 10 if peg and peg < 1.0 else 7 if peg and peg < 2.5 else 3 if peg and peg < 5 else 1
        composite_score = round(momentum_score + growth_score + value_score, 1)

        results.append({
            'Ticker': ticker,
            '3M_Change_%': round(change_3m, 1),
            'Score': composite_score,
            'Price': round(current_price, 2),
            'MarketCap_B': round(market_cap, 1),
            'Trailing_PE': round(trailing_pe, 2) if trailing_pe else None,
            'Forward_PE': round(forward_pe, 2) if forward_pe else None,
            'Rev_Growth_%': round(rev_growth*100, 1),
            'PEG': peg
        })
        print(f"  ✅ {ticker}: {change_3m:.1f}% | Score: {composite_score}")
    except:
        print(f"  ❌ {ticker} (skipped)")
        continue

df = pd.DataFrame(results)
if not df.empty:
    df = df.sort_values(by='Score', ascending=False)
    df.to_csv('watchlist_CA.csv', index=False)
    print(f"\n✅ Canadian Watchlist updated with {len(df)} stocks")
else:
    print("No Canadian stocks found")
