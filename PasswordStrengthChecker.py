password = input("Enter password: ")

# Check length
if len(password) < 6:
    print("Too short password")
else:
    has_letter = False
    has_digit = False

    # Loop through each character
    for ch in password:
        if ch.isalpha():
            has_letter = True
        elif ch.isdigit():
            has_digit = True

    # Check strength
    if has_letter and has_digit:
        print("Strong password")
    elif has_letter:
        print("Weak password")
    else:
        print("Invalid password")
