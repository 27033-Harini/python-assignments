def evaluate_conditions(a: bool, b: bool, c: bool) -> bool:
    return sum((a, b, c)) >= 2


def get_boolean_input(prompt: str) -> bool:
    while True:
        try:
            value = input(prompt).strip().lower()

            if value == "true":
                return True
            elif value == "false":
                return False
            else:
                raise ValueError("Please enter True or False.")

        except ValueError as error:
            print("Invalid input:", error)


# Obtain input from the user
a = get_boolean_input("Enter first boolean value (True/False): ")
b = get_boolean_input("Enter second boolean value (True/False): ")
c = get_boolean_input("Enter third boolean value (True/False): ")

result = evaluate_conditions(a, b, c)

print("Result:", result)