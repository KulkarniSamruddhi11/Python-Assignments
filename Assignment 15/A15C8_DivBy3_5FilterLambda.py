DivBy3_5 = lambda no: True if no%3==0 and no%5==0 else False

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

    FData = list(filterX(DivBy3_5, Data))
    print("Numbers divided by 3 and 5 are: ", FData)


if __name__ == "__main__":
    main()
#this file contains user defined filterX instead of built in filter...