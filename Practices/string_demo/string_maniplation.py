with open(input("enter the file name:")) as f:
    total = 0
    count = 0
    for line in f:
        pos = line.find(":")
        val = line[pos+1:].rstrip()
        print("current val: ",val)
        total = total + int(val)
        print("current total: ",total)
        count = count +1
        print("current count: ",count)
    print(f"avg rent:{total}/{count}",total/count)
