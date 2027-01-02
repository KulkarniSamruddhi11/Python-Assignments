def DivisibleBy5(No):
    if (No%5==0):
        return True
    else:
        return False
    
def main():
    Num = int(input("Enter a Number: "))
    
    Ans = DivisibleBy5(Num)
    print(Ans)

if __name__=="__main__":
    main()