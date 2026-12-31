# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 300,
    "AMZN": 170
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

# Display available stocks
print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

# Get number of stocks
n = int(input("\nHow many stocks do you want to buy? "))

# Get user input
for i in range(n):
    stock = input("\nEnter stock name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock] * quantity
        total_investment += investment

        print("Stock:", stock)
        print("Investment Value:", investment)

    else:
        print("Stock not available!")

# Display total investment
print("\n===== PORTFOLIO SUMMARY =====")
print("Total Investment Value:", total_investment)
print("Thank you!")AAPL