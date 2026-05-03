# 📊 Thushara's Local Investing AI Agent

A fully local, private AI-powered investing assistant that runs on your MacBook Pro every morning.

It scans US and Canadian stocks, calculates a smart composite score, and gives you clear, actionable recommendations for **MooMoo paper trading**.

---

## ✨ Features

- Daily scanning of US (NYSE + NASDAQ) and Canadian (TSX) stocks
- Rich metrics: Score, 3M Momentum, PEG, Trailing/Forward PE, Revenue Growth, Market Cap
- Separate tables for US and Canadian stocks
- Smart AI analysis using local `qwen2.5:14b` model
- Automatic daily Markdown reports
- Easy-to-edit watchlists (`watchlist_US.csv` and `watchlist_CA.csv`)
- Fully automated with macOS launchd

---

## 📁 Project Structure
investing-ai-agent/
├── watchlist_US.csv          ← Edit your US stocks here
├── watchlist_CA.csv          ← Edit your Canadian stocks here
├── src/
│   ├── scanner_US.py         ← Runs at 6:00 AM
│   ├── scanner_CA.py         ← Runs at 6:15 AM
│   └── main.py               ← Main report at 7:30 AM
├── reports/                  ← Daily Markdown reports
├── logs/
└── README.md
text---

## 🚀 How to Use

### 1. Run manually

```bash
cd ~/Projects/investing-ai-agent
conda activate invest-agent

# Scan markets
python src/scanner_US.py
python src/scanner_CA.py

# Generate daily report
python src/main.py
2. Daily Automation (already set up)

6:00 AM → US scanner
6:15 AM → Canadian scanner
7:30 AM → Full report + AI analysis

Reports are saved in the reports/ folder.

📝 Editing Watchlists
Simply open watchlist_US.csv or watchlist_CA.csv in any text editor (or Excel) and add/remove tickers.
Example:
csvTicker,Notes
NVDA,Core AI Leader
SHOP.TO,Canadian Growth Star

💼 MooMoo Paper Trading Tips

Use the Recommended Portfolio Allocation section as your starting point.
Follow the AI’s weekly action plan.
Track your virtual trades and compare them with the agent’s picks.
Start small and learn from the daily reports.


🛠️ Tech Stack

Python 3.12 + Conda environment
Local LLM: qwen2.5:14b (via Ollama)
yfinance + direct Yahoo Finance API
macOS launchd for automation


📅 Next Steps (Optional)

Add more stocks to the scanners
Add weekly performance summary
Add email/Slack notification
Fine-tune scoring formula


Built with ❤️ by Thushara
Your own private, local investing AI agent.
