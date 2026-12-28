Square = lambda no: no*no

def mapX(Task, Elements):
    Result = []
    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)
    return Result

def main():
    Data = []
    total = int(input("Enter number of numbers to be entered: "))
    for i in range(1, total+1, 1):
        num = int(input(f"Enter number {i}: "))
        Data.append(num)

    MData = list(mapX(Square, Data))
    print("The squares are: ", MData)


if __name__ == "__main__":
    main()
#this file contains user defined mapX instead of built in map...