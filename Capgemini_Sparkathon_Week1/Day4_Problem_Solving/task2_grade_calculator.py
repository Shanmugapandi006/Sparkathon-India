"""Task 2: assign a simple grade based on a mark from 0 to 100."""

try:
    mark = float(input("Enter mark (0-100): "))
    if not 0 <= mark <= 100:
        print("Invalid mark. Enter a value from 0 to 100.")
    elif mark >= 90:
        print("Grade: A")
    elif mark >= 75:
        print("Grade: B")
    elif mark >= 60:
        print("Grade: C")
    elif mark >= 40:
        print("Grade: D")
    else:
        print("Grade: F")
except ValueError:
    print("Invalid input. Enter a number.")
