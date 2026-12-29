from typing import Any, Dict, List


def invert_dict(input_dict: Dict[Any, Any]) -> Dict[Any, List[Any]]:
    inverted_dict: Dict[Any, List[Any]] = {}

    for key, value in input_dict.items():
        if value not in inverted_dict:
            inverted_dict[value] = []

        inverted_dict[value].append(key)

    return inverted_dict


# Obtain input from the user
input_dict = {}

n = int(input("Enter the number of key-value pairs: "))

for i in range(n):
    key = input(f"Enter key {i + 1}: ")
    value = input(f"Enter value {i + 1}: ")

    input_dict[key] = value

print("Original dictionary:", input_dict)
print("Inverted dictionary:", invert_dict(input_dict))