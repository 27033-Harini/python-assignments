from typing import Tuple
import math


def solve_quad(a: float, b: float, c: float) -> Tuple[float, float]:
    if not all(math.isfinite(x) for x in (a, b, c)):
        raise ValueError("Coefficients must be finite numbers.")

    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero.")

    discriminant = b**2 - 4 * a * c

    if not math.isfinite(discriminant):
        raise ValueError("Numerical overflow while calculating the discriminant.")

    if discriminant < 0:
        raise ValueError("The equation has no real roots.")

    root1 = (-b + math.sqrt(discriminant)) / (2 * a)
    root2 = (-b - math.sqrt(discriminant)) / (2 * a)

    return (root1, root2)


# Obtain input and handle errors
while True:
    try:
        a = float(input("Enter coefficient a: "))
        b = float(input("Enter coefficient b: "))
        c = float(input("Enter coefficient c: "))

        roots = solve_quad(a, b, c)

        print("Roots of the quadratic equation:", roots)
        break

    except ValueError as error:
        print("Invalid input:", error)

    except OverflowError:
        print("Error: The entered values are too large.")