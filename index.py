
# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

total_investment = 0
portfolio = []

print("===== STOCK PORTFOLIO TRACKER =====")

# Ask user how many stocks they want to enter
n = int(input("Enter number of stocks: "))

for i in range(n):

    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

        price = stock_prices[stock_name]

        investment = price * quantity

        total_investment += investment

        portfolio.append([stock_name, quantity, price, investment])

        print("Stock added successfully!")

    else:
        print("Stock not available in our database!")

# Display portfolio
print("\n===== YOUR STOCK PORTFOLIO =====")

for stock in portfolio:
    print("Stock:", stock[0])
    print("Quantity:", stock[1])
    print("Price:", stock[2])
    print("Investment:", stock[3])
    print("-------------------------")

print("Total Investment Value:", total_investment)

# Save portfolio in a text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("----------------------\n")

    for stock in portfolio:
        file.write(
            f"{stock[0]} | Quantity: {stock[1]} | "
            f"Price: {stock[2]} | Investment: {stock[3]}\n"
        )

    file.write(
        f"\nTotal Investment: {total_investment}"
    )

print("\nPortfolio saved successfully in portfolio.txt")
