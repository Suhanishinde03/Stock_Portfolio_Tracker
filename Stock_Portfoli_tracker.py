import csv
import os
from datetime import datetime

# ─────────────────────────────────────────────
#  HARDCODED STOCK PRICES  (price in USD)
# ─────────────────────────────────────────────
STOCK_PRICES = {
    "AAPL":  180.00,   # Apple Inc.
    "TSLA":  250.00,   # Tesla Inc.
    "GOOGL": 140.00,   # Alphabet Inc.
    "AMZN":  178.00,   # Amazon.com Inc.
    "MSFT":  415.00,   # Microsoft Corp.
    "NFLX":  605.00,   # Netflix Inc.
    "META":  505.00,   # Meta Platforms Inc.
    "NVDA":  880.00,   # NVIDIA Corp.
}

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))  # same folder as script


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────

def show_available_stocks() -> None:
    """Print the available stocks and their prices."""
    print("\n  ┌─────────────────────────────────────────┐")
    print("  │        AVAILABLE STOCKS & PRICES        │")
    print("  ├──────────┬──────────────────────┬────────┤")
    print("  │  Ticker  │  Company             │  Price │")
    print("  ├──────────┼──────────────────────┼────────┤")

    names = {
        "AAPL": "Apple Inc.",
        "TSLA": "Tesla Inc.",
        "GOOGL": "Alphabet Inc.",
        "AMZN": "Amazon.com Inc.",
        "MSFT": "Microsoft Corp.",
        "NFLX": "Netflix Inc.",
        "META": "Meta Platforms Inc.",
        "NVDA": "NVIDIA Corp.",
    }

    for ticker, price in STOCK_PRICES.items():
        company = names.get(ticker, "")
        print(f"  │  {ticker:<8}│  {company:<20}│ ${price:>6.2f} │")

    print("  └──────────┴──────────────────────┴────────┘\n")


def get_portfolio_from_user() -> dict:
    """Interactively collect stock names and quantities from the user."""
    portfolio = {}
    print("  Enter stock tickers and quantities (type 'done' when finished).")
    print("  Example: AAPL  →  then enter quantity: 10\n")

    while True:
        ticker = input("  Stock ticker (or 'done'): ").strip().upper()

        if ticker == "DONE":
            if not portfolio:
                print("  ⚠  Portfolio is empty. Add at least one stock.\n")
                continue
            break

        if ticker not in STOCK_PRICES:
            print(f"  ⚠  '{ticker}' not found. Choose from: {', '.join(STOCK_PRICES)}\n")
            continue

        if ticker in portfolio:
            print(f"  ⚠  '{ticker}' already added (qty: {portfolio[ticker]}). Use a different ticker.\n")
            continue

        while True:
            try:
                qty = int(input(f"  Quantity for {ticker}: ").strip())
                if qty <= 0:
                    print("  ⚠  Quantity must be a positive integer.")
                else:
                    portfolio[ticker] = qty
                    print(f"  ✅  Added {qty} × {ticker} @ ${STOCK_PRICES[ticker]:.2f}\n")
                    break
            except ValueError:
                print("  ⚠  Please enter a valid whole number.")

    return portfolio


def calculate_portfolio(portfolio: dict) -> list:
    """Return list of rows: (ticker, qty, price, total)."""
    rows = []
    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        total = price * qty
        rows.append((ticker, qty, price, total))
    return rows


def display_portfolio(rows: list) -> float:
    """Pretty-print the portfolio table and return grand total."""
    print("\n" + "=" * 56)
    print("           📊  YOUR STOCK PORTFOLIO SUMMARY")
    print("=" * 56)
    print(f"  {'Ticker':<8} {'Qty':>6}  {'Price':>10}  {'Value':>12}")
    print("  " + "-" * 52)

    grand_total = 0.0
    for ticker, qty, price, total in rows:
        print(f"  {ticker:<8} {qty:>6}  ${price:>9.2f}  ${total:>11.2f}")
        grand_total += total

    print("  " + "-" * 52)
    print(f"  {'TOTAL INVESTMENT':>30}   ${grand_total:>11.2f}")
    print("=" * 56 + "\n")
    return grand_total


# ─────────────────────────────────────────────
#  FILE SAVING
# ─────────────────────────────────────────────

def save_to_txt(rows: list, grand_total: float) -> str:
    """Save portfolio summary to a .txt file and return the path."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(OUTPUT_DIR, f"portfolio_{timestamp}.txt")

    with open(filename, "w") as f:
        f.write("=" * 50 + "\n")
        f.write("       STOCK PORTFOLIO SUMMARY\n")
        f.write(f"       Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"{'Ticker':<10} {'Qty':>6}  {'Price':>10}  {'Value':>12}\n")
        f.write("-" * 44 + "\n")
        for ticker, qty, price, total in rows:
            f.write(f"{ticker:<10} {qty:>6}  ${price:>9.2f}  ${total:>11.2f}\n")
        f.write("-" * 44 + "\n")
        f.write(f"{'TOTAL':<10} {'':>6}  {'':>10}  ${grand_total:>11.2f}\n")
        f.write("\n" + "=" * 50 + "\n")

    return filename


def save_to_csv(rows: list, grand_total: float) -> str:
    """Save portfolio data to a .csv file and return the path."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(OUTPUT_DIR, f"portfolio_{timestamp}.csv")

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Ticker", "Quantity", "Price (USD)", "Total Value (USD)"])
        for ticker, qty, price, total in rows:
            writer.writerow([ticker, qty, f"{price:.2f}", f"{total:.2f}"])
        writer.writerow([])
        writer.writerow(["TOTAL", "", "", f"{grand_total:.2f}"])

    return filename


def prompt_save(rows: list, grand_total: float) -> None:
    """Ask user if they want to save results."""
    print("  Would you like to save your portfolio results?")
    print("  [1] Save as .txt")
    print("  [2] Save as .csv")
    print("  [3] Save both")
    print("  [4] Skip / Don't save")

    choice = input("\n  Enter choice (1-4): ").strip()

    if choice in ("1", "3"):
        path = save_to_txt(rows, grand_total)
        print(f"  💾  Saved TXT → {path}")
    if choice in ("2", "3"):
        path = save_to_csv(rows, grand_total)
        print(f"  💾  Saved CSV → {path}")
    if choice == "4":
        print("  ℹ  Results not saved.")
    if choice not in ("1", "2", "3", "4"):
        print("  ⚠  Invalid choice — results not saved.")

    print()


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main() -> None:
    print("\n" + "=" * 56)
    print("      💹  STOCK PORTFOLIO TRACKER  💹")
    print("=" * 56)

    while True:
        show_available_stocks()

        portfolio = get_portfolio_from_user()
        rows = calculate_portfolio(portfolio)
        grand_total = display_portfolio(rows)

        prompt_save(rows, grand_total)

        again = input("  Track another portfolio? (y/n): ").strip().lower()
        if again != "y":
            print("\n  Thank you for using Stock Portfolio Tracker. Goodbye! 👋\n")
            break


if __name__ == "__main__":
    main()