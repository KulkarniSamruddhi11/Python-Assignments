def Arithmetic(no1, no2):
    addition = no1 + no2
    subtraction = no1 - no2
    multiplication = no1 * no2
    division = no1 / no2

    return addition, subtraction, multiplication, division


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    ans = Arithmetic(num1, num2)

    print("Addition is:", ans[0])
    print("Subtraction is:", ans[1])
    print("Multiplication is:", ans[2])
    print("Division is:", ans[3])


if __name__ == "__main__":
    main()