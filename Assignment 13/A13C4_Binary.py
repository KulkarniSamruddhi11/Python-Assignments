def Binary(no):
    return bin(no)[2:]


def main():
    num = int(input("Enter a number: "))
    ans = Binary(num)
    print(f"Binary equivalent of {num} is {ans}.")


if __name__ == "__main__":
    main()