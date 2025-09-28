students = ["Alice", "Rabecca", "Blessing", "David", "John"]
marks = [85, 92, 78, 88, 95]

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"

average = sum(marks) / len(marks)

print("Student Marks Summary:
")
for i in range(len(students)):
    grade = get_grade(marks[i])
    print(f"{students[i]}: {marks[i]} – Grade {grade}")

print(f"
Average marks: {average:.1f}")
