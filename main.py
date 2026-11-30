def calculator():
    print("===== SIMPLE CALCULATOR =====")
    print("Available operations: +  -  *  /")

    while True:
        try:
            num1 = float(input("\nEnter first number: "))
            operator = input("Enter operation (+, -, *, /): ").strip()
            num2 = float(input("Enter second number: "))

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero.")
                    continue
                result = num1 / num2
            else:
                print("Invalid operation. Please use +, -, * or /.")
                continue

            print("Result:", result)

            again = input("Do you want another calculation? (y/n): ").lower()
            if again != "y":
                print("Thank you for using the calculator!")
                break

        except ValueError:
            print("Invalid input. Please enter numbers only.")

if __name__ == "__main__":
    calculator()
