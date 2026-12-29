from typing import Tuple
import math


def solve_quad(a: float, b: float, c: float) -> Tuple[float, float]:
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero in a quadratic equation.")

    discriminant = b**2 - 4*a*c

    if discriminant < 0:
        raise ValueError("The equation has no real roots.")

    root1 = (-b + math.sqrt(discriminant)) / (2*a)
    root2 = (-b - math.sqrt(discriminant)) / (2*a)

    return (root1, root2)


# Example execution
print(solve_quad(1, -5, 6))
print(solve_quad(1, -4, 4))