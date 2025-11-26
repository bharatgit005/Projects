n = 0
try:
    start_num = int(input("enter starting number:"))
    num_of_iteration = int(input("enter how many number to be printed from starting number:"))
    print(f"printing next {num_of_iteration} numbers starting from {start_num}\n")
    while (n < num_of_iteration):
        start_num = start_num + 1
        n = n + 1
        result = start_num
        print(result)
except:
    print("invalid input")

    

