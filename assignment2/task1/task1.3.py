def evaluate_conditions(a: bool, b: bool, c: bool) -> bool:
    return sum((a, b, c)) >= 2


# Obtain input from the user
a = input("Enter first boolean value (True/False): ").strip().lower() == "true"
b = input("Enter second boolean value (True/False): ").strip().lower() == "true"
c = input("Enter third boolean value (True/False): ").strip().lower() == "true"

result = evaluate_conditions(a, b, c)

print("Result:", result)