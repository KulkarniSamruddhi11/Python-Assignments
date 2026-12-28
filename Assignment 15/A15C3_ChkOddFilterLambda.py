ChkOdd = lambda no: False if no%2==0 else True

def filterX(Task, Elements):
    Result = []
    for no in Elements:
        Ret = Task(no)
        if Ret==True:
            Result.append(no)
    return Result
       

def main():
    Data = []
    total = int(input("Enter number of numbers to be entered: "))
    for i in range(1, total+1, 1):
        num = int(input(f"Enter number {i}: "))
        Data.append(num)

    FData = filterX(ChkOdd, Data)
    print("The odd numbers are: ", FData)


if __name__ == "__main__":
    main()
#this file contains user defined filterX instead of built in filter...