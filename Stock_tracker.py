# Stock Portfolio Tracker - CodeAlpha Python Task 2

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 125,
}

portfolio = {}
total_investment = 0

print("=== STOCK PORTFOLIO TRACKER ===")
print("Available stocks:")
for stock, price in stock_prices.items():
    print(f"  {stock}: ${price}")
print("Type 'done' when you finish adding stocks.\n")

while True:
    name = input("Enter stock name: ").upper().strip()

    if name == "DONE":
        break

    if name not in stock_prices:
        print("Stock not available. Choose from the list above.\n")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than 0.\n")
            continue
    except ValueError:
        print("Please enter a valid number.\n")
        continue

    portfolio[name] = portfolio.get(name, 0) + quantity
    print(f"Added {quantity} share(s) of {name}.\n")

if not portfolio:
    print("No stocks entered.")
else:
    print("\n=== PORTFOLIO SUMMARY ===")
    lines = []
    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        total_investment += value
        line = f"{stock}: {qty} x ${stock_prices[stock]} = ${value}"
        print(line)
        lines.append(line)

    print(f"\nTotal Investment: ${total_investment}")

    # Optional: save result to a text file
    save = input("\nSave result to file? (yes/no): ").lower().strip()
    if save == "yes":
        with open("portfolio.txt", "w") as f:
            f.write("PORTFOLIO SUMMARY\n")
            f.write("\n".join(lines))
            f.write(f"\n\nTotal Investment: ${total_investment}\n")
        print("Saved to portfolio.txt")