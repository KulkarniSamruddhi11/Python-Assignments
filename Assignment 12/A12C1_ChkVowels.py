def Chk_Vowel(c):
    vowels = "AEIOUaeiou"    

    if c in vowels:
        return "Vowel"
    return "Consonant"
        

def main():
    char = input("Enter a character: ")
    ans = Chk_Vowel(char)
    print(f"Character {char} is {ans}.")


if __name__ == "__main__":
    main()