from pathlib import Path
import csv
from datetime import datetime


def save_txt_report(filepath: str, rows, total: float) -> None:
    path = Path(filepath)
    with path.open("w", encoding="utf-8") as f:
        f.write("STOCK PORTFOLIO REPORT\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"{'STOCK':<10}{'QTY':<10}{'PRICE':<12}{'VALUE':<12}\n")
        f.write("-" * 44 + "\n")
        for symbol, qty, price, value in rows:
            f.write(f"{symbol:<10}{qty:<10}{price:<12.2f}{value:<12.2f}\n")
        f.write("-" * 44 + "\n")
        f.write(f"{'TOTAL':<10}{'':<10}{'':<12}{total:<12.2f}\n")


def save_csv_report(filepath: str, rows, total: float) -> None:
    path = Path(filepath)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        for symbol, qty, price, value in rows:
            writer.writerow([symbol, qty, f"{price:.2f}", f"{value:.2f}"])
        writer.writerow(["TOTAL", "", "", f"{total:.2f}"])