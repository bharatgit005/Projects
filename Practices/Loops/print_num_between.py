counter = 0
try:
    start_num = int(input("enter start number:"))
    end_num = int(input("enter end number:"))
except:
    print("Invalid input")
print(f"printing numbers from {start_num} to {end_num}")
print(start_num)
while (start_num < end_num):
    start_num = start_num + 1
    result = start_num
    print(result)
