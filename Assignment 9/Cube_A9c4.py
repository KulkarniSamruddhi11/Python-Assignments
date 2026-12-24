def Cube(no):
    result = no*no*no
    return result

def main():
    num = int(input("Enter a number: "))
    ans = Cube(num)
    print(f"Cube of {num} is: {ans}")

if __name__=="__main__":
    main()