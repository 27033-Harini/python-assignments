from typing import List
import math


def is_prime(number: int) -> bool:
    if number < 2:
        return False

    for i in range(2, math.isqrt(number) + 1):
        if number % i == 0:
            return False

    return True


def filter_primes(numbers: List[int]) -> List[int]:
    return [number for number in numbers if is_prime(number)]


# Obtain input from the user
while True:
    try:
        user_input = input(
            "Enter integers separated by spaces: "
        ).strip()

        if not user_input:
            raise ValueError("Input cannot be empty.")

        numbers = list(map(int, user_input.split()))

        prime_numbers = filter_primes(numbers)

        print("Prime numbers:", prime_numbers)
        break

    except ValueError as error:
        print("Invalid input:", error)