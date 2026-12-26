"""Task 1: use a condition to classify an integer."""

try:
    number = int(input("Enter an integer: "))
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")
except ValueError:
    print("Invalid input. Enter a whole number.")
