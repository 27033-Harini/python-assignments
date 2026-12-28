# Python 2 Program: Student Information System

# Accepting user details
name = raw_input("Enter student name: ")
age = input("Enter student age: ")

# Creating a dictionary
student = {
    "name": name,
    "age": age,
    "marks": 85,
    "total_marks": 100
}

# Displaying student information
print "\n----- Student Information -----"
print "Name:", student["name"]
print "Age:", student["age"]
print "Marks:", student["marks"]

# Calculating percentage
percentage = (student["marks"] * 100) / student["total_marks"]
print "Percentage:", percentage, "%"

# Checking eligibility
if student["marks"] >= 50:
    print "Result: Pass"
else:
    print "Result: Fail"

# Iterating through dictionary
print "\n----- Student Details -----"
for key, value in student.iteritems():
    print key, ":", value