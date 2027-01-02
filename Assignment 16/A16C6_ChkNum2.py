def ChkNum2(No):
    if (No==0):
        print("Number is Zero")
    
    elif (No>0):
        print("Positive Number")
        
    else:
        print("Negative Number")

def main():
    Num = int(input("Enter a Number: "))
    
    ChkNum2(Num)

if __name__=="__main__":
    main()