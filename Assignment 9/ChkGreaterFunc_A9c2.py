def ChkGreater(n1, n2):
    if (n1>n2):
        return n1
    else:
        return n2

def main():
    no1= int(input("Enter first number: "))
    no2= int(input("Enter second number: "))

    ans = ChkGreater(no1, no2)
    print(f"{ans} is greater")

if __name__=="__main__":
    main()