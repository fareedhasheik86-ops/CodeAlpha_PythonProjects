#stock portfolio tracker
stocks ={
    "AAPL":180,
    "TSLA":250,
    "GOOGLE":200,
    "AMZN":150
}
print("Welcome to Stock portfolio Tracker")
total_investment = 0
while True:
    stock_name = input("Enter stock name(or type 'done' to finish):").upper()
    if stock_name == "DONE":
        break
    if stock_name in stocks:
        quantity = int(input(f"Enter quantity of {stock_name}:"))
        investment = stocks[stock_name]*quantity 
        total_investment+=investment
        print(f"investment in {stock_name}:${investment}")
    else:
      print("stock not found!")
print("\nTotal Investment Value:$",total_investment)
 #option file saving
file = open("investment_report.txt","w")
file.write(f"Total Investment Value:${total_investment}")
file.close()
print("Report saved as investment_report.txt")