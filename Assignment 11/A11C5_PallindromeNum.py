def Check_Pallindrome(no):
    num = no
    reverse = 0

    while no > 0:
        number = no%10
        reverse = (reverse * 10) + number
        no = no // 10

    if num == reverse:
        return True
    else:
        return False


def main():
    num = int(input("Enter a number: "))
    ans = Check_Pallindrome(num)

    if ans == True:
        print(f"{num} is a Pallindrome number.")
    else:
        print(f"{num} is not a Pallindrome number.")


if __name__ == "__main__":
    main()