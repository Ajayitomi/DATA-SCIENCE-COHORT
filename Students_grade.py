import csv
import statistics


def main():
    students_list = load_students("student_data.csv")
    display_results(students_list)
    display_statistics(students_list)


def load_students(filename):
    students = []
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        for student in reader:
            name = student["Name"]
            course = student["Course"]
            try:
                score = float(student["Score"])
            except ValueError:
                print(f"Invalid score for student {name}. Skipping this entry.")
                continue

            students.append({
                "Name": name,
                "Course": course,
                "Score": score,
                "Grade": calculate_grade(score)
            })
    return students


def calculate_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def display_results(students):
    print("\n--- Student Grades ---")
    for s in students:
        print(f"{s['Name']} ({s['Course']}): {s['Score']} -> {s['Grade']}")


def display_statistics(students):
    if not students:
        print("No valid student data found.")
        return

    scores = [s["Score"] for s in students]
    print("\n--- Class Statistics ---")
    print(f"Average Score: {statistics.mean(scores):.2f}")
    print(f"Median Score:  {statistics.median(scores):.2f}")
    print(f"Highest Score: {max(scores)}")
    print(f"Lowest Score:  {min(scores)}")


if __name__ == "__main__":
    main()
