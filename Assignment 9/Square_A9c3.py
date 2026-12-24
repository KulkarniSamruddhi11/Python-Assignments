def Square(no):
    result = no*no
    return result

def main():
    num = int(input("Enter a number: "))
    ans = Square(num)
    print(f"Square of {num} is: {ans}")

if __name__=="__main__":
    main()