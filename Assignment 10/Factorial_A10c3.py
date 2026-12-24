def Factorial(no):
    result = 1
    for i in range(1, no+1):
        result = result * i
    return result    
        
def main():
    num = int(input("Enter a number for its factorial: "))
    ans = Factorial(num)
    print(f"{num}! is : {ans}")

if __name__=="__main__":
    main()