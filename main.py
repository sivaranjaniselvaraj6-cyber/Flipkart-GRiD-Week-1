
# =======================================================
#       PROGRAMMING LOGIC PRACTICE HUB
#       FLIPKART GRiD - WEEK 1 LEARNING PROJECT
# =======================================================

def display_header():
    print("=" * 60)
    print("       PROGRAMMING LOGIC PRACTICE HUB")
    print("       FLIPKART GRiD - WEEK 1")
    print("=" * 60)


def calculator():
    print("\n--- SIMPLE CALCULATOR ---")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose an operation: ")

    if choice == "1":
        print("Result:", num1 + num2)
    elif choice == "2":
        print("Result:", num1 - num2)
    elif choice == "3":
        print("Result:", num1 * num2)
    elif choice == "4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Division by zero is not allowed.")
    else:
        print("Invalid operation.")


def even_odd():
    print("\n--- EVEN OR ODD CHECKER ---")

    number = int(input("Enter a number: "))

    if number % 2 == 0:
        print(number, "is an Even number.")
    else:
        print(number, "is an Odd number.")


def largest_number():
    print("\n--- LARGEST OF THREE NUMBERS ---")

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))

    if a >= b and a >= c:
        largest = a
    elif b >= a and b >= c:
        largest = b
    else:
        largest = c

    print("The largest number is:", largest)


def multiplication_table():
    print("\n--- MULTIPLICATION TABLE ---")

    number = int(input("Enter a number: "))

    for i in range(1, 11):
        print(number, "x", i, "=", number * i)


def sum_natural_numbers():
    print("\n--- SUM OF NATURAL NUMBERS ---")

    number = int(input("Enter a positive integer: "))

    if number <= 0:
        print("Please enter a positive integer.")
    else:
        total = 0

        for i in range(1, number + 1):
            total += i

        print("Sum of natural numbers:", total)


def main():
    display_header()

    name = input("\nEnter your name: ")
    print("\nWelcome,", name, "!")
    
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Simple Calculator")
        print("2. Even or Odd Checker")
        print("3. Largest of Three Numbers")
        print("4. Multiplication Table")
        print("5. Sum of Natural Numbers")
        print("6. Exit")
        print("===============================")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            calculator()
        elif choice == "2":
            even_odd()
        elif choice == "3":
            largest_number()
        elif choice == "4":
            multiplication_table()
        elif choice == "5":
            sum_natural_numbers()
        elif choice == "6":
            print("\nThank you for using the Practice Hub!")
            print("Keep learning and improving your programming skills!")
            break
        else:
            print("Invalid choice. Please select between 1 and 6.")


if __name__ == "__main__":
    main()
