def AreaCircle(radius, pi=3.14):
    area = pi*radius*radius
    return area


def main():
    rad = float(input("Enter radius of circle: "))

    ans = AreaCircle(rad)
    print(f"Area of circle is: {ans}")


if __name__ == "__main__":
    main()