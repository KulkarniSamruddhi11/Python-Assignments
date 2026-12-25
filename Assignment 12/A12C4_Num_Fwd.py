def Num_Fwd(no):
    for i in range(1, no+1, 1):
        print(i, end=" ")


def main():
    num = int(input("Enter a number: "))
    Num_Fwd(num)


if __name__ == "__main__":
    main()