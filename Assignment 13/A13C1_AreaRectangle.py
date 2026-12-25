def AreaRectangle(length, width):
    area = length * width
    return area


def main():
    len = float(input("Enter length of rectangle: "))
    wid = float(input("Enter width of rectangle: "))

    ans = AreaRectangle(len, wid)
    print(f"Area of rectangle is: {ans}")


if __name__ == "__main__":
    main()