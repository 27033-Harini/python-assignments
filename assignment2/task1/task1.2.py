from typing import Tuple
import math


def solve_quad(a: float, b: float, c: float) -> Tuple[float, float]:
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero.")

    discriminant = b**2 - 4*a*c

    if discriminant < 0:
        raise ValueError("The equation has no real roots.")

    root1 = (-b + math.sqrt(discriminant)) / (2*a)
    root2 = (-b - math.sqrt(discriminant)) / (2*a)

    return (root1, root2)


# Obtain input from the user
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

try:
    roots = solve_quad(a, b, c)
    print("Roots of the quadratic equation:", roots)
except ValueError as error:
    print("Error:", error)