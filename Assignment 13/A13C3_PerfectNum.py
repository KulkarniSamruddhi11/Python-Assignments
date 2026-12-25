def PerfectNum(no):
    sum = 0

    for i in range(1, no):
        if no % i == 0:
            sum += i

    return sum == no


def main():
    num = int(input("Enter a number: "))
    ans = PerfectNum(num)

    if ans:
        print(f"{num} is a Perfect number.")
    else:
        print(f"{num} is not a Perfect number.")


if __name__ == "__main__":
    main()