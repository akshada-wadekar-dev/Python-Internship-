stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 200
}

total = 0

print("Stock Portfolio Tracker")

n = int(input("Enter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if name in stocks:
        investment = stocks[name] * quantity
        total += investment
        print("Investment:", investment)
    else:
        print("Stock not available!")

print("Total Investment:", total)

with open("stock_result.txt", "w") as file:
    file.write("Total Investment: " + str(total))

print("Result saved successfully!")