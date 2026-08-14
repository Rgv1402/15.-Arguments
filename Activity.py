def total_cost(bill_amount, tip_perc):
    total = bill_amount +(1 + 0.01* tip_perc)
    total = round(total,2)
    print(f"Please pay ${total}")
bill = float(input("Enter the bill amount: "))
tip = float(input("Enter the tip percentage: "))

total_cost(bill, tip)