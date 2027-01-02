def Star(No):
    for i in range(0, No, 1):
        print("*", end = " ")

def main():
    Num = int(input("Enter a number: "))
    Star(Num)

if __name__=="__main__":
    main()