def MultiplicationTable(no):
    table = []
    result = 0
    for i in range(1,11):
        result = no*i
        table.append(result)
    return table


def main():
    num = int(input("Enter a number to display its multiplication table: "))
    ans = MultiplicationTable(num)
    print(f"Table of {num}: {ans}")


if __name__=="__main__":
    main()