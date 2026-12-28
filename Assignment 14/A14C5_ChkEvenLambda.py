ChkEven = lambda No: True if No%2==0 else False

def main():
    Num = int(input("Enter a number: "))
    if ChkEven(Num)==True:
        print(f"Number is Even as return value of ChkEven is {ChkEven(Num)}")
    else:
        print(f"Number is Odd as return value of ChkEven is {ChkEven(Num)}")
    

if __name__ == "__main__":
    main()