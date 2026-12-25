def Prime(no):
    if no == 1:
        return "Nether prime nor composite"
    for i in range(2, no):
        if (no % i == 0):
            return "Composite"
    return "Prime"
        

def main():
    num = int(input("Enter a number: "))
    ans = Prime(num)
    print(f"Number {num} is {ans}.")


if __name__=="__main__":
    main()