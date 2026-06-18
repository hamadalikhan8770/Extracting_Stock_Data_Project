from pathlib import Path

import pandas as pd
import yfinance as yf


OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

print("Downloading Tesla stock data for the last 30 days...")

tesla = yf.Ticker("TSLA")
history = tesla.history(period="1mo").reset_index()

csv_path = OUTPUT_DIR / "tesla_last_30_days.csv"
history.to_csv(csv_path, index=False)

print(f"Saved {len(history)} rows to {csv_path}")
print("\nPreview:")
print(history[["Date", "Open", "Close", "Volume"]].head())

summary = pd.DataFrame(
    {
        "metric": ["rows", "min_close", "max_close", "avg_volume"],
        "value": [
            len(history),
            round(history["Close"].min(), 2),
            round(history["Close"].max(), 2),
            int(history["Volume"].mean()),
        ],
    }
)

summary_path = OUTPUT_DIR / "summary.csv"
summary.to_csv(summary_path, index=False)
print(f"\nSaved summary metrics to {summary_path}")

html_path = OUTPUT_DIR / "report.html"
html_path.write_text(
    (
        "<html><head><title>Extracting Stock Data Project</title>"
        "<style>body{font-family:Arial;padding:32px;background:#111827;color:#f9fafb}"
        "table{border-collapse:collapse;margin-top:16px;width:100%;max-width:900px}"
        "th,td{border:1px solid #374151;padding:10px;text-align:left}"
        "th{background:#1f2937}h1,h2{margin-bottom:8px}</style></head><body>"
        "<h1>Extracting Stock Data Project</h1>"
        "<p>Verified starter output for Tesla stock extraction.</p>"
        "<h2>Summary</h2>"
        f"{summary.to_html(index=False)}"
        "<h2>Preview</h2>"
        f"{history[['Date', 'Open', 'Close', 'Volume']].head().to_html(index=False)}"
        "</body></html>"
    ),
    encoding="utf-8",
)
print(f"Saved HTML report to {html_path}")
