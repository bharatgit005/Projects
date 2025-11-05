
#conditional statement execution like if, while etc
hrs = float(input("enter hours:"))
rate_per_hrs = float(input("enter rate per hour:"))
if hrs <= 0 or rate_per_hrs <= 0:
    print("value cannot be zero")
    exit()
gross_pay = hrs * rate_per_hrs
print("gross pay is:",gross_pay)