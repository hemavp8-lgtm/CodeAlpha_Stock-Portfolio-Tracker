
# Stock Portfolio Tracker Using Python

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

# Store user stock details
portfolio = {}

print("======================================")
print("       STOCK PORTFOLIO TRACKER")
print("======================================")

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print("\nEnter stock names and quantities.")
print("Type 'done' when you finish.\n")

# Get user input
while True:

    stock = input("Enter stock name: ").upper().strip()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Invalid stock name! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

        print("Stock added successfully!\n")

    except ValueError:
        print("Please enter a valid whole number!\n")

# Calculate investment
total_investment = 0

print("\n======================================")
print("          INVESTMENT REPORT")
print("======================================")

report = "STOCK PORTFOLIO REPORT\n"
report += "======================================\n"

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    details = (
        f"\nStock Name: {stock}"
        f"\nPrice: ${price}"
        f"\nQuantity: {quantity}"
        f"\nInvestment: ${investment}\n"
    )

    print(details)
    report += details

print("======================================")
print(f"TOTAL INVESTMENT: ${total_investment}")
print("======================================")

report += f"\nTOTAL INVESTMENT: ${total_investment}"

# Save report in text file
with open("stock_report.txt", "w") as file:
    file.write(report)

print("\nReport saved successfully!")
print("File name: stock_report.txt")

print("\nThank you for using Stock Tracker!")
