def Divisible(no):
    if (no%3==0 and no%5==0):
        return True
    else:
        return False
    
def main():
    num = int(input("Enter a number: "))
    ans = Divisible(num)
    if ans == True:
        print(f"{num} is divisible by 3 and 5")
    else:
        print(f"{num} is not divisible by 3 and 5")

if __name__=="__main__":
    main()