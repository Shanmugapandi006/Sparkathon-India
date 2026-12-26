"""Task 5: use a while loop to add numbers from 1 through n."""

try:
    n = int(input("Enter a positive integer: "))
    if n < 1:
        print("Enter an integer greater than zero.")
    else:
        total = 0
        current = 1
        while current <= n:
            total += current
            current += 1
        print(f"Sum from 1 to {n}: {total}")
except ValueError:
    print("Invalid input. Enter a whole number.")
