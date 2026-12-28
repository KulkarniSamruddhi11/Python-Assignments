Greater_than5 = lambda s: len(s)

def filterX(Task, Elements):
    Result = []
    for stg in Elements:
        len_val = Task(stg)
        if len_val>5:
            Result.append(stg)
    return Result

def main():
    Data = []
    total = int(input("Enter number of numbers to be entered: "))
    
    for i in range(1, total+1, 1):
        nstring = input(f"Enter string number {i}: ")
        Data.append(nstring)
    
    FData = filterX(Greater_than5, Data)
    print("Strings having length greater than 5: ", FData)

if __name__=="__main__":
    main()
#this file contains user defined lambdaX instead of built in lambda...