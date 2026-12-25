def Sum_of_Num(no):
    sum = 0
    while no>0:
        number = no % 10
        sum += number
        no = no//10
    return sum
        

def main():
    num = int(input("Enter a number: "))
    ans = Sum_of_Num(num)
    print(f"Sum of numbers in {num} is {ans}.")


if __name__=="__main__":
    main()