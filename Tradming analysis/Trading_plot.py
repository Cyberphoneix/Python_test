"""
Download and plot daily NIFTY 50 (NSEI) data.

Investing.com blocks many automated HTTP requests, so this script uses Yahoo
Finance's NIFTY 50 feed (^NSEI) and saves the OHLCV data to CSV.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf


SYMBOL = "^NSEI"
OUTPUT_DIR = Path(__file__).resolve().parent
CSV_PATH = OUTPUT_DIR / "nifty50_daily.csv"
PLOT_PATH = OUTPUT_DIR / "nifty50_daily_chart.png"


def download_nifty(start="2026-01-01", end="2026-11-29"):
    """Download daily NIFTY 50 data and return a clean DataFrame."""
    data = yf.download(
        SYMBOL,
        start=start,
        end=end,
        interval="1d",
        auto_adjust=False,
        progress=False,
    )

    if data.empty:
        raise RuntimeError(
            "No NIFTY 50 data was returned. Check the date range or internet connection."
        )

    # yfinance can return columns such as ('Close', '^NSEI').
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data = data.rename_axis("Date").reset_index()

    if "Close" not in data.columns:
        raise RuntimeError("The downloaded data does not contain a Close column.")

    data["Date"] = pd.to_datetime(data["Date"])
    return data.sort_values("Date").reset_index(drop=True)


def plot_nifty(data):
    """Create a line chart of the NIFTY 50 closing price."""
    plt.figure(figsize=(14, 7))
    plt.plot(data["Date"], data["Close"], color="#1f77b4", linewidth=1.5)

    plt.title("NIFTY 50 - Daily Closing Price", fontsize=16)
    plt.xlabel("Date")
    plt.ylabel("Closing Price")
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(PLOT_PATH, dpi=150)
    plt.show()


def main():
    print("Downloading daily NIFTY 50 data...")
    data = download_nifty()

    data.to_csv(CSV_PATH, index=False)
    print(f"Saved {len(data)} rows to: {CSV_PATH}")
    print(data.tail())

    plot_nifty(data)
    print(f"Saved chart to: {PLOT_PATH}")


if __name__ == "__main__":
    main()

