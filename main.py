"""
Student Marks Calculator
A beginner-friendly command-line program for five subjects.
"""

SUBJECTS = ["Physics", "Chemistry", "Mathematics", "English", "Computer Science"]
PASS_MARKS = 33


def get_mark(subject):
    """Ask for one subject mark and validate it is between 0 and 100."""
    while True:
        raw = input(f"Enter marks for {subject} (0-100): ").strip()
        try:
            mark = float(raw)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 0 <= mark <= 100:
            return mark

        print("Marks must be between 0 and 100. Try again.")


def calculate_result(marks):
    """Return total, percentage, grade, and pass/fail status."""
    if not marks:
        raise ValueError("At least one subject mark is required.")
    if any(not isinstance(m, (int, float)) or not 0 <= m <= 100 for m in marks):
        raise ValueError("Every mark must be a number between 0 and 100.")

    total = sum(marks)
    percentage = total / len(marks)

    if any(mark < PASS_MARKS for mark in marks):
        status = "FAIL"
    else:
        status = "PASS"

    if status == "FAIL":
        grade = "F"
    elif percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    elif percentage >= 33:
        grade = "E"
    else:
        grade = "F"

    return {
        "total": total,
        "maximum": len(marks) * 100,
        "percentage": percentage,
        "grade": grade,
        "status": status,
    }


def main():
    print("=" * 42)
    print("       STUDENT MARKS CALCULATOR")
    print("=" * 42)

    student_name = input("Enter student name: ").strip()
    if not student_name:
        student_name = "Student"

    marks = []
    for subject in SUBJECTS:
        marks.append(get_mark(subject))

    result = calculate_result(marks)

    print("\n" + "=" * 42)
    print("             RESULT REPORT")
    print("=" * 42)
    print(f"Student: {student_name}")
    for subject, mark in zip(SUBJECTS, marks):
        print(f"{subject:<20} {mark:>6.1f}/100")
    print("-" * 42)
    print(f"Total:       {result['total']:.1f}/{result['maximum']}")
    print(f"Percentage:  {result['percentage']:.2f}%")
    print(f"Grade:       {result['grade']}")
    print(f"Result:      {result['status']}")
    print("=" * 42)
    print("Note: This is a sample calculator, not an official marksheet.")


if __name__ == "__main__":
    main()
