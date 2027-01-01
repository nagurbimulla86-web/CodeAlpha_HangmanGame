# CodeAlpha Task 2
# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

while True:
    stock = input(
        "\nEnter stock name (or 'done' to finish): "
    ).upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        print("Available stocks:", list(stock_prices.keys()))
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\n----- Your Portfolio -----")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_investment += value

    print(stock, "Quantity:", quantity,
          "Total Value: Rs.", value)

print("\nTotal Investment: Rs.", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Report\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(
            f"{stock}: Quantity={quantity}, Value=Rs.{value}\n"
        )

    file.write(f"Total Investment: Rs.{total_investment}")

print("\nPortfolio saved successfully!")
