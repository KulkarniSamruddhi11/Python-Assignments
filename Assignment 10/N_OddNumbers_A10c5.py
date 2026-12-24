def OddNum(no):
    odd = []
    for i in range(1, no+1):
        if (i%2 == 1):
            odd.append(i)
    return odd


def main():
    num = int(input("Enter a number: "))
    ans = OddNum(num)
    print(f"Odd numbers till {num} are: {ans}")

if __name__=="__main__":
    main()