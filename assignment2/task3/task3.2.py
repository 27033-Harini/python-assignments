def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial is not defined for negative integers.")

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


# Obtain input from the user
while True:
    try:
        number = int(input("Enter a non-negative integer: "))

        result = factorial(number)

        print("Factorial:", result)
        break

    except ValueError as error:
        print("Invalid input:", error)