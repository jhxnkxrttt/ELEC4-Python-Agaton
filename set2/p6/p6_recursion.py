
# P6: Recursion Toolkit
# ELEC 4 - Python
# Set 2

# 1. Factorial using recursion
def factorial(n):
    # Base case
    if n == 0 or n == 1:
        return 1

    # Recursive call
    return n * factorial(n - 1)


# 2. Fibonacci using recursion
def fibonacci(n):
    # Base case
    if n <= 1:
        return n

    # Recursive call
    return fibonacci(n - 1) + fibonacci(n - 2)


# 3. Sum of numbers using recursion
def sum_numbers(n):
    # Base case
    if n <= 0:
        return 0

    # Recursive call
    return n + sum_numbers(n - 1)


# 4. Search an item using recursion
def search(items, target):
    # Base case
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    # Recursive call
    return search(items[1:], target)


# Main program
def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Search an Item")
        print("5. Exit")

        choice = input("Choose a function (1-5): ")

        if choice == "1":
            try:
                n = int(input("Enter a number: "))

                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(n))

            except ValueError:
                print("Invalid input! Please enter an integer.")

        elif choice == "2":
            try:
                n = int(input("Enter the number of terms: "))

                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    sequence = []
                    for i in range(n):
                        sequence.append(fibonacci(i))

                    print("Fibonacci sequence:", sequence)

            except ValueError:
                print("Invalid input! Please enter an integer.")

        elif choice == "3":
            try:
                n = int(input("Enter a number: "))

                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Sum:", sum_numbers(n))

            except ValueError:
                print("Invalid input! Please enter an integer.")

        elif choice == "4":
            try:
                items = input(
                    "Enter numbers separated by spaces: "
                ).split()

                items = [int(x) for x in items]

                target = int(input("Enter the number to search: "))

                if search(items, target):
                    print("Target found!")
                else:
                    print("Target not found.")

            except ValueError:
                print("Invalid input! Please enter integers.")

        elif choice == "5":
            print("Thank you for using Recursion Toolkit!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()
