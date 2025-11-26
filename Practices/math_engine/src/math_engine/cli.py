import argparse
from .operations import add, sub, multiply, divide

def main():
    parser = argparse.ArgumentParser(description="Math Engine CLI")

    parser.add_argument("operations",choices=["add","sub","multiply","Divide"])
    parser.add_argument("a",type=float)
    parser.add_argument("b", type=float)

    args = parser.parse_args()

    if args.operations == "add":
        print(add(args.a, args.b))
    
    if args.operations == "sub":
        print(sub(args.a, args.b))
    
    if args.operations == "multiply":
        print(multiply(args.a, args.b))
    
    if args.operations == "Divide":
        print(divide(args.a, args.b))
    

