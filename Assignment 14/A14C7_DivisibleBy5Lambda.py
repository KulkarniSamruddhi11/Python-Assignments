DivisibleBy5 = lambda No: True if No%5==0 else False

def main():
    Num = int(input("Enter a number: "))
    if DivisibleBy5(Num)==True:
        print(f"Number is divisible by 5 \nThe return value of DivisibleBy5 is {DivisibleBy5(Num)}")
    else:
        print(f"Number is not divisible by 5 \nThe return value of DivisibleBy5 is {DivisibleBy5(Num)}")
    

if __name__ == "__main__":
    main()