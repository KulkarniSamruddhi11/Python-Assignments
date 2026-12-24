def Natural(no):
    result = 0
    for i in range(1, no+1):
        result = result + i
    return result    
        
def main():
    num = int(input("Enter a number: "))
    ans = Natural(num)
    print(f"Sum of {num} natural numbers is: {ans}")

if __name__=="__main__":
    main()