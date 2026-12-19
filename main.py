rowSize = int(input("Enter the number of rows : "))

if rowSize < 1:
    print("Please enter a positive number.")
else:
    for i in range(1, rowSize + 1):
        width = 2 * min(i, rowSize - i + 1) - 1
        print(" " * ((rowSize - width) // 2), end="")

        num = 1
        for _ in range(width):
            print(num, end="")
            num += 1
        print()
