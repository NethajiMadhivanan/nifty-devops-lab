from flask import Flask, render_template, jsonify
import yfinance as yf

app = Flask(__name__)

NIFTY_STOCKS = {
    "RELIANCE.NS": "Reliance Industries",
    "TCS.NS": "Tata Consultancy Services",
    "HDFCBANK.NS": "HDFC Bank",
    "INFY.NS": "Infosys",
    "ICICIBANK.NS": "ICICI Bank"
}

@app.route('/')
def home():
    return render_template("index.html", stocks=NIFTY_STOCKS)

@app.route('/api/stock/<ticker>')
def get_stock_data(ticker):
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        data = {
            "name": NIFTY_STOCKS.get(ticker, ticker),
            "price": info.get("currentPrice", "Data Unavailable"),
            "high_52": info.get("fiftyTwoWeekHigh", "N/A"),
            "low_52": info.get("fiftyTwoWeekLow", "N/A"),
            "pe_ratio": round(info.get("trailingPE", 0), 2) if info.get("trailingPE") else "N/A",
            "profit_margin": f"{round(info.get('profitMargins', 0) * 100, 2)}%" if info.get("profitMargins") else "N/A",
        }
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": "Failed to fetch data"}), 500

if __name__ == "__main__":
    app.run(debug=True)
