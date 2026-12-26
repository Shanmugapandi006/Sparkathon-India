"""Task 4: use a for loop to count down to zero."""

try:
    start = int(input("Enter a starting number (0 or more): "))
    if start < 0:
        print("Please enter zero or a positive number.")
    else:
        for number in range(start, -1, -1):
            print(number)
        print("Countdown complete!")
except ValueError:
    print("Invalid input. Enter a whole number.")
