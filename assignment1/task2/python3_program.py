
# Python 3 Program: Student Information System

def get_valid_integer(prompt, minimum, maximum):
    """Accept an integer within the specified range."""
    while True:
        try:
            value = int(input(prompt))

            if minimum <= value <= maximum:
                return value

            print(f"Please enter a value between {minimum} and {maximum}.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")


def calculate_percentage(marks, total_marks):
    """Calculate percentage safely."""
    if total_marks <= 0:
        return 0

    return (marks / total_marks) * 100


def main():
    print("===== Student Information System =====\n")

    # Accept student details
    name = input("Enter student name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    age = get_valid_integer("Enter student age: ", 1, 120)
    marks = get_valid_integer("Enter student marks (0-100): ", 0, 100)

    total_marks = 100

    # Store student information
    student = {
        "name": name,
        "age": age,
        "marks": marks,
        "total_marks": total_marks
    }

    # Calculate percentage and result
    percentage = calculate_percentage(marks, total_marks)
    result = "Pass" if marks >= 50 else "Fail"

    # Display student information
    print("\n===== Student Information =====")
    print(f"Name       : {student['name']}")
    print(f"Age        : {student['age']}")
    print(f"Marks      : {student['marks']}/{student['total_marks']}")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Result     : {result}")

    # Display all dictionary details
    print("\n===== All Student Details =====")
    for key, value in student.items():
        print(f"{key.replace('_', ' ').title():15}: {value}")


if __name__ == "__main__":
    main()
