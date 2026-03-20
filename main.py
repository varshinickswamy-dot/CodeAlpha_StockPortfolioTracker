from stocks import STOCK_PRICES
from portfolio import Portfolio
from report import save_txt_report, save_csv_report


def show_available_stocks():
    print("\nAvailable stocks:")
    print("-" * 40)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<8} -> ${price:.2f}")
    print("-" * 40)


def get_valid_symbol():
    while True:
        symbol = input("Enter stock symbol (or 'done' to finish): ").strip().upper()
        if symbol == "DONE":
            return "DONE"
        if symbol in STOCK_PRICES:
            return symbol
        print("Invalid symbol. Choose from the available stock list.")


def get_valid_quantity():
    while True:
        qty = input("Enter quantity: ").strip()
        if not qty.isdigit():
            print("Quantity must be a positive integer.")
            continue
        qty = int(qty)
        if qty <= 0:
            print("Quantity must be greater than zero.")
            continue
        return qty


def print_portfolio(portfolio):
    rows = portfolio.detailed_rows(STOCK_PRICES)
    total = portfolio.total_investment(STOCK_PRICES)

    print("\nYour Portfolio Summary")
    print("=" * 60)
    print(f"{'STOCK':<10}{'QTY':<10}{'PRICE':<12}{'VALUE':<12}")
    print("-" * 60)
    for symbol, qty, price, value in rows:
        print(f"{symbol:<10}{qty:<10}{price:<12.2f}{value:<12.2f}")
    print("-" * 60)
    print(f"{'TOTAL INVESTMENT':<34}${total:.2f}")
    print("=" * 60)

    return rows, total


def main():
    print("\n=== STOCK PORTFOLIO TRACKER ===")
    print("Build your portfolio using manually defined stock prices.")

    show_available_stocks()

    portfolio = Portfolio()

    while True:
        symbol = get_valid_symbol()
        if symbol == "DONE":
            break
        quantity = get_valid_quantity()
        portfolio.add_stock(symbol, quantity)
        print(f"Added: {symbol} x {quantity}")

    if not portfolio.holdings:
        print("\nNo stocks entered. Exiting program.")
        return

    rows, total = print_portfolio(portfolio)

    choice = input("\nDo you want to save the report? (y/n): ").strip().lower()
    if choice == "y":
        txt_name = "portfolio_report.txt"
        csv_name = "portfolio_report.csv"

        save_txt_report(txt_name, rows, total)
        save_csv_report(csv_name, rows, total)

        print(f"\nSaved: {txt_name}")
        print(f"Saved: {csv_name}")

    print("\nDone. Thank you for using Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()