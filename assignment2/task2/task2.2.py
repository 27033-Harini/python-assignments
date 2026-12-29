from typing import Any, Dict, List


def invert_dict(input_dict: Dict[Any, Any]) -> Dict[Any, List[Any]]:
    inverted_dict: Dict[Any, List[Any]] = {}

    for key, value in input_dict.items():
        if value not in inverted_dict:
            inverted_dict[value] = []

        inverted_dict[value].append(key)

    return inverted_dict


# Obtain input from the user
while True:
    try:
        n = int(input("Enter the number of key-value pairs: "))

        if n < 0:
            raise ValueError("Number of pairs cannot be negative.")

        input_dict = {}

        for i in range(n):
            key = input(f"Enter key {i + 1}: ").strip()
            value = input(f"Enter value {i + 1}: ").strip()

            if not key or not value:
                raise ValueError("Keys and values cannot be empty.")

            input_dict[key] = value

        print("Original dictionary:", input_dict)
        print("Inverted dictionary:", invert_dict(input_dict))
        break

    except ValueError as error:
        print("Invalid input:", error)