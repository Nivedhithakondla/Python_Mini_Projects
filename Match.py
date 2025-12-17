while True:
    # Display menu
    print("Menu:")
    print("1. Add")
    print("2. Sub")
    print("3. Mul")
    print("4. Divide")
    print("5. Exit")

    # Take user choice
    choice = input("Enter your choice (1-5): ")

    # Exit option
    if choice == '5':
        print("Exiting the calculator. Goodbye!")
        break

    # Check if valid choice
    if choice in ['1', '2', '3', '4']:
        # Get numbers
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Enter numbers only.")
            continue

        # Perform the chosen operation
        if choice == '1':  # Add
            result = num1 + num2
            print(f"Result = {result}")
        elif choice == '2':  # Subtract
            result = num1 - num2
            print(f"Result = {result}")
        elif choice == '3':  # Multiply
            result = num1 * num2
            print(f"Result = {result}")
        elif choice == '4':  # Divide
            if num2 != 0:
                result = num1 / num2
                print(f"Result = {result}")
            else:
                print("Error! Division by zero is not allowed.")

    else:
        print("Invalid choice! Please select from 1–5.")
