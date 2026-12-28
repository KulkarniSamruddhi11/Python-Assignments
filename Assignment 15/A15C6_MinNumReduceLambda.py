MinNum = lambda no1, no2:no2 if no1==0 else(no1 if no1<no2 else no2)

def reduceX(Task, Elements):
    for no in Elements:
        Ret = 0
    for no in Elements:
        Ret = Task(Ret,no)
    return Ret

def main():
    Data = []
    total = int(input("Enter number of numbers to be entered: "))
    
    for i in range(1, total+1, 1):
        num = int(input(f"Enter number {i}: "))
        Data.append(num)
    
    RData = reduceX(MinNum, Data)
    print("The minimum number is: ", RData)

if __name__=="__main__":
    main()
#this file contains user defined reduceX instead of built in reduce...