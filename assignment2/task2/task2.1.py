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
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

prime_numbers = filter_primes(numbers)

print("Prime numbers:", prime_numbers)