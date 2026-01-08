import random

def main():
    height = int(input("Enter the height: "))

    for i in range(height):
        spaces = " "*(height-i-1)
        trees = "8"*((i * 2) +1) 
        print(spaces + trees)

    for _ in range(2):
        print((" "*(height-1))+"#")

    print("\n")

    for i in range(height):
        spaces = " "*(height-i-1)
        print(spaces, end="")
        for _ in range((i*2)+1):
            if(random.randint(0, i) == 1):
                trees = "o"
            else:
                trees = "^"
            print(trees, end="")
        print("")

    for _ in range(2):
        print((" "*(height-1))+"#")

    print("\n")

    for i in range(height):
        spaces = " " * (height-i-1)
        trees = (i*2)+1
        row = []
        for _ in range(trees):
            if(random.random() < 0.2):
                row.append("o")
            else:
                row.append("^")
        print(spaces + "".join(row))
    
    for _ in range(2):
        print((" "*(height-1))+"#")


if __name__ == "__main__":
    main()