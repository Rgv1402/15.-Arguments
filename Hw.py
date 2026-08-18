def total_bill(bill, tip_perc):
    final_bill = bill + (1+0.01*tip_perc)
    final_bill = round(final_bill, 2)
    print(f"Please pay ${final_bill}")
    return final_bill


bill = float(input("Enter total bill: "))
tip_perc = float(input("Enter tip percentage: "))
total_bill(bill, tip_perc)

def seatings(guests):
    '''\nThis recursive function finds seating arrangements for the guests'''
    if guests == 0 or guests == 1:
        return 1
    else:
        return guests * seatings(guests-1)

print(seatings.__doc__)
guests = int(input("Enter no. of guests: "))
print(f"Seating arrangements for {guests} guests:", seatings(guests))