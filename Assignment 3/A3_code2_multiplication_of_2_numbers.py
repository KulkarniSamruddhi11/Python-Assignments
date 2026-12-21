def Multiplication(no1, no2):
    Result = 0
    Result = no1 * no2
    return Result


def main():
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number: "))

    Ans = Multiplication(num1, num2)
    print(Ans)

if __name__=="__main__":
    main()
