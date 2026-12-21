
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

print("Welcome to Stock Portfolio Tracker!")

# Get number of stocks
n = int(input("Enter the number of stocks: "))

# Loop through each stock
for i in range(n):

    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        price = stock_prices[stock_name]

        investment = price * quantity

        total_investment += investment

        print("Stock Name:", stock_name)
        print("Stock Price: $", price)
        print("Quantity:", quantity)
        print("Investment Value: $", investment)

    else:
        print("Stock not found!")

# Display total investment
print("\n---------------------------")
print("Total Investment: $", total_investment)
print("---------------------------")

# Save result in a text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Tracker\n")
    file.write("Total Investment: $" + str(total_investment))

print("Portfolio saved successfully!")
