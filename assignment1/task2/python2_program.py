
# Python 2 Program: Student Information System

def get_valid_integer(prompt, minimum, maximum):
    """Accept an integer within the specified range."""
    while True:
        try:
            value = int(raw_input(prompt))

            if minimum <= value <= maximum:
                return value

            print "Please enter a value between %d and %d." % (minimum, maximum)

        except ValueError:
            print "Invalid input. Please enter a whole number."


def calculate_percentage(marks, total_marks):
    """Calculate percentage safely."""
    if total_marks <= 0:
        return 0.0

    return (float(marks) / total_marks) * 100


def main():
    print "===== Student Information System =====\n"

    # Accept student details
    name = raw_input("Enter student name: ").strip()

    while not name:
        print "Name cannot be empty."
        name = raw_input("Enter student name: ").strip()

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
    print "\n===== Student Information ====="
    print "Name       : %s" % student["name"]
    print "Age        : %d" % student["age"]
    print "Marks      : %d/%d" % (student["marks"], student["total_marks"])
    print "Percentage : %.2f%%" % percentage
    print "Result     : %s" % result

    # Display all dictionary details
    print "\n===== All Student Details ====="
    for key, value in student.iteritems():
        print "%-15s: %s" % (key.replace("_", " ").title(), value)


if __name__ == "__main__":
    main()
