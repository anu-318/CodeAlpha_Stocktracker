import csv

# Sample prices typed in by hand (not live market data)
PRICES = {"AAPL": 180, "TSLA": 250, "GOOG": 140, "MSFT": 370, "AMZN": 150}


def get_portfolio():
    portfolio = {}
    print("Available stocks:", ", ".join(PRICES))

    while True:
        name = input("\nStock name (or 'done'): ").strip().upper()
        if name == "DONE":
            return portfolio
        if name not in PRICES:
            print("Stock not found.")
            continue

        try:
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity <= 0:
            print("Quantity must be more than 0.")
            continue

        portfolio[name] = portfolio.get(name, 0) + quantity


def show_summary(portfolio):
    total = 0
    print("\n--- Your Portfolio ---")
    for name, quantity in portfolio.items():
        value = PRICES[name] * quantity
        total += value
        print(f"{name}: {quantity} x ${PRICES[name]} = ${value}")
    print("Total investment: $", total, sep="")
    return total


def save_to_csv(portfolio, total):
    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        for name, quantity in portfolio.items():
            writer.writerow([name, quantity, PRICES[name], PRICES[name] * quantity])
        writer.writerow(["TOTAL", "", "", total])
    print("Saved to portfolio.csv")


def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered.")
        return
    total = show_summary(portfolio)
    if input("\nSave to CSV? (y/n): ").strip().lower() == "y":
        save_to_csv(portfolio, total)


if __name__ == "__main__":
    main()
