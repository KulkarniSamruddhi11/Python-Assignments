def Reverse_Num(no):
    reverse = 0
    while no > 0:
        number = no % 10
        reverse = (reverse * 10) + number
        no = no // 10
    return reverse


def main():
    num = int(input("Enter a number: "))
    ans = Reverse_Num(num)
    print(f"Reverse of {num} is {ans}.")


if __name__ == "__main__":
    main()