import sys

def calculate_result(name, marks):
    total = sum(marks)
    percentage = total / 5

    if all(mark >= 35 for mark in marks):
        result = "Pass"
    else:
        result = "Fail"

    if percentage > 60:
        eligibility = "Eligible"
    else:
        eligibility = "Ineligible"

    return total, percentage, result, eligibility


if __name__ == "__main__":
    name = sys.argv[1]
    marks = [int(x) for x in sys.argv[2:7]]

    total, percentage, result, eligibility = calculate_result(name, marks)

    print("\n------ Student Marks Report ------")
    print("Student Name:", name)
    print("Marks:", marks)
    print("Total Marks:", total, "/ 500")
    print("Percentage:", percentage, "%")
    print("Result:", result)
    print("Eligibility:", eligibility)