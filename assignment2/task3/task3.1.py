def classify_number(number: int) -> str:
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    else:
        return "zero"


# Obtain input from the user
while True:
    try:
        number = int(input("Enter an integer: "))

        result = classify_number(number)

        print("The number is:", result)
        break

    except ValueError:
        print("Invalid input. Please enter a valid integer.")