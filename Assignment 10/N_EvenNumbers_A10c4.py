def EvenNum(num):
    even = []
    result = 0
    for i in range(1,num+1):
        if (i%2==0):
            even.append(i)
    return even 

def main():
    no = int(input("Enter a number: "))
    ans = EvenNum(no)
    print(f"Even numbers till {no} are: {ans}")

if __name__=="__main__":
    main()