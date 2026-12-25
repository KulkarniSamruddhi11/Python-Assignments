def Factors(no):
    factors = []

    for i in range(1, no + 1):
        if no % i == 0:
            factors.append(i)

    return factors


def main():
    num = int(input("Enter a number: "))
    ans = Factors(num)
    print(f"Factors of {num} are: {ans}")


if __name__ == "__main__":
    main()