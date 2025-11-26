smallest = None
largest = None
while True:
    val = input("enter number")
    if(val == "Done"):
        break
    try:
        val = float(val)
    except:
        print("Invalid Input")
        continue
    if (largest is None or val > largest):
        largest = val
    if (smallest is None or val < smallest):
        smallest = val
        
print("largest", smallest)
print("smallest", largest)
