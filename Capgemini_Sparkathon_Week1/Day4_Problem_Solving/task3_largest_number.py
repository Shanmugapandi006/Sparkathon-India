"""Task 3: find the largest among three numbers without max()."""

try:
    first = float(input("First number: "))
    second = float(input("Second number: "))
    third = float(input("Third number: "))

    largest = first
    if second > largest:
        largest = second
    if third > largest:
        largest = third

    print("Largest:", largest)
except ValueError:
    print("Invalid input. Enter valid numbers.")
