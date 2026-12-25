def Count(no):
    return len(str(no))
        

def main():
    num = int(input("Enter a number: "))
    ans = Count(num)
    print(f"Count of digits in {num} is {ans}.")


if __name__=="__main__":
    main()