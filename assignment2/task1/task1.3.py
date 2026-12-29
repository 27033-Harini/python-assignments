def evaluate_conditions(a: bool, b: bool, c: bool) -> bool:
    return sum((a, b, c)) >= 2


# Example execution
print(evaluate_conditions(True, True, False))
print(evaluate_conditions(True, False, False))
print(evaluate_conditions(True, True, True))
print(evaluate_conditions(False, False, False))