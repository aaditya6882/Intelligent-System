students = [
    {"name": "Ram", "roll": 1, "marks": [75, 80, 70]},
    {"name": "Sita", "roll": 2, "marks": [85, 90, 88]},
]


def add_student(name, roll, marks):
    student = {"name": name, "roll": roll, "marks": marks}
    students.append(student)
    return student


def display_students():
    for student in students:
        print(
            f"Name: {student['name']}, Roll number: {student['roll']}, "
            f"Marks: {student['marks']}"
        )


def average_mark(student):
    """Return the average mark for one student."""
    return sum(student["marks"]) / len(student["marks"])


def calculate_average(a, b, c):
    return (a + b + c) / 3


def highestMarks(students):

    marks = []

    for student in students:
        marks.append(student["marks"])

    highestMarks = marks[0]

    for mark in marks:
        if mark > highestMarks:
            highestMarks = mark

    return highestMarks


if __name__ == "__main__":
    add_student("Hari", 3, [78, 82, 90])

    print("All students:")
    display_students()

    print("\nStudent averages:")
    for student in students:
        print(f"{student['name']}: {average_mark(student):.2f}")

    print(f"\nHighest marks: {highestMarks(students)}")
    print(f"\nAverage marks of Highest marks: {sum(highestMarks(students)) / len(highestMarks(students)):.2f}")

    name = input("\nEnter your name: ").strip()
    if name:
        print("Uppercase:", name.upper())
        print("Number of characters:", len(name))
        print("First character:", name[0])
        print("Last character:", name[-1])
    else:
        print("Please enter at least one character.")

    names = ["Ram", "Sita", "Hari", "Gita", "Mina"]
    names.append("Ravi")
    names.remove("Mina")

    print("\nNames:")
    for name in names:
        print(name)

    print("Total number of names:", len(names))

    values = (10, 5, 20)
    x, y, z = values

    print("\nTuple values after unpacking:")
    print("x =", x)
    print("y =", y)
    print("z =", z)

    student_names = {"Ram", "Sita", "Ram", "Hari", "Sita"}
    print("\nStudent names set:", student_names)

    student = {
        "name": "Ram",
        "age": 20,
        "course": "Computer Science",
    }

    print("\nName:", student["name"])
    print("Age:", student["age"])

    student["age"] = 21
    student["grade"] = "A"

    print("\nUpdated student information:")
    for key, value in student.items():
        print(key, ":", value)

        student_details = {
            "name": "Sita",
            "age": 21,
            "course": "Computer Science",
            "marks": [85, 90, 88],
        }

        print("\nExercise 3 - Student information:")
        for key, value in student_details.items():
            print(key, ":", value)

    print("\nAverage of three numbers:", calculate_average(70, 80, 90))
