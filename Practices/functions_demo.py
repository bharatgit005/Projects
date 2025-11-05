def add(a, b):
  add = a + b
  return add

def sub(a, b):
  sub = a - b
  return sub
 

try:
  action = int(input("enter your desired action:\n1-->add\n2-->subtraction\n: "))
  
  x = float(input("enter 1st number: "))
  y = float(input("enter 2nd number: "))
  if (action == 1):
    addition = add(x, y)
    print("addition of two numbers:", addition)
  elif (action == 2):
    subtraction = sub(x, y)
    print("subtraction of two numbers:", subtraction)
  else:
    print("enter correct action")

except ValueError:
  print("enter correct option")

  

