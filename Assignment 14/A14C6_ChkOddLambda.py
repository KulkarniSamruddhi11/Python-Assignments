ChkOdd = lambda No: False if No%2==0 else True

def main():
    Num = int(input("Enter a number: "))
    if ChkOdd(Num)==True:
        print(f"Number is Odd as return value of ChkOdd is {ChkOdd(Num)}")
    else:
        print(f"Number is Even as return value of ChkOdd is {ChkOdd(Num)}")
    

if __name__ == "__main__":
    main()