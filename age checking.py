# Program to check enrollment eligibility based on age
# Required age range: 10 - 20 years

try:
    # Input age
    age = int(input("Enter student's age: "))

    # Outer conditional statement: Check if the age is at least 10
    if age >= 10:
        # Inner conditional statement: Check if the age is 20 or less
        if age <= 20:
            print("Status: Student can enroll in the class.")
        else:
            # Inner else: Age is > 20
            print("Status: Enrollment denied. Student is too old (> 20).")
    else:
        # Outer else: Age is < 10
        print("Status: Enrollment denied. Student is too young (< 10).")

except ValueError:
    print("Invalid input. Please enter a valid number for age.")
