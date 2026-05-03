import pandas as pd
from datetime import datetime
from langchain_ollama import ChatOllama
import os

REPORT_DIR = "reports"
os.makedirs(REPORT_DIR, exist_ok=True)

print(f"🚀 Thushara's Investing AI Agent - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")

# Load both watchlists with Notes
us_df = pd.read_csv('watchlist_US.csv')
ca_df = pd.read_csv('watchlist_CA.csv')

print(f"Loaded {len(us_df)} US + {len(ca_df)} Canadian stocks\n")

# Combine for overall analysis
combined = pd.concat([us_df, ca_df], ignore_index=True)

def save_report(us_df, ca_df, analysis):
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"{REPORT_DIR}/Daily_Report_{date_str}.md"
    
    with open(filename, "w") as f:
        f.write(f"# 📊 Thushara's Daily Investing Report\n")
        f.write(f"**Date:** {date_str} | **Time:** {datetime.now().strftime('%H:%M')}\n\n")
        
        # Portfolio suggestion
        f.write("## 💼 Recommended Portfolio Allocation (MooMoo Paper Trading)\n\n")
        top3 = combined.nlargest(3, 'Score')
        allocations = [40, 30, 20]
        for i, row in enumerate(top3.itertuples()):
            f.write(f"- **{row.Ticker}**: {allocations[i]}% (Score: {row.Score})\n")
        f.write("- **Cash**: 10%\n\n")
        
        # Separate tables
        f.write("## 📈 US Stocks\n\n")
        f.write(us_df.sort_values(by='Score', ascending=False).round(2).to_markdown(index=False))
        
        f.write("\n\n## 📈 Canadian Stocks\n\n")
        f.write(ca_df.sort_values(by='Score', ascending=False).round(2).to_markdown(index=False))
        
        f.write("\n\n## 🤖 AI Analysis & Recommendation\n\n")
        f.write(analysis)
        
        f.write("\n\n## 📝 Weekly Performance Tracker (fill manually)\n\n")
        f.write("| Stock | Entry Price | Current Price | % Change | Notes |\n")
        f.write("|-------|-------------|---------------|----------|-------|\n")
        f.write("|       |             |               |          |       |\n\n")
        
        f.write("---\n*Local AI Agent • For MooMoo Paper Trading Only*")
    print(f"\n💾 Rich Report saved: {filename}")

def analyze(combined):
    llm = ChatOllama(model="qwen2.5:14b", temperature=0.5)
    top = combined.nlargest(6, 'Score')
    
    prompt = f"""Date: {datetime.now().strftime('%Y-%m-%d')}

Top stocks:
{top.to_string(index=False)}

Give **short, bullet-point** MooMoo paper trading advice:
1. Top 3 stocks this week and why
2. One key risk for the #1 stock
3. Simple action plan"""

    response = llm.invoke(prompt)
    print(response.content)
    return response.content

if not combined.empty:
    print("📈 US Stocks:")
    print(us_df.sort_values(by='Score', ascending=False).round(2))
    print("\n📈 Canadian Stocks:")
    print(ca_df.sort_values(by='Score', ascending=False).round(2))
    
    analysis = analyze(combined)
    save_report(us_df, ca_df, analysis)
else:
    print("No data available.")
