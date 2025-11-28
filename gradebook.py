import csv
import statistics


def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    return max(marks_dict.values())

def find_min_score(marks_dict):
    return min(marks_dict.values())



def assign_grades(marks_dict):
    grades = {}
    for name, score in marks_dict.items():
        if score >= 90:
            grades[name] = "A"
        elif score >= 80:
            grades[name] = "B"
        elif score >= 70:
            grades[name] = "C"
        elif score >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades


def grade_distribution(grades_dict):
    dist = {"A":0,"B":0,"C":0,"D":0,"F":0}
    for g in grades_dict.values():
        dist[g] += 1
    return dist



def manual_entry():
    marks = {}
    n = int(input("Enter number of students: "))
    for _ in range(n):
        name = input("Enter student name: ")
        score = int(input("Enter marks: "))
        marks[name] = score
    return marks


def load_from_csv():
    marks = {}
    filename = input("Enter CSV filename (example: data.csv): ")

    try:
        with open(filename, newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 2:
                    name = row[0]
                    score = int(row[1])
                    marks[name] = score
        print("CSV Loaded Successfully!")
    except Exception as e:
        print("Error loading CSV:", e)

    return marks



def pass_fail_lists(marks_dict):
    passed = [name for name, score in marks_dict.items() if score >= 40]
    failed = [name for name, score in marks_dict.items() if score < 40]
    return passed, failed



def print_table(marks_dict, grades_dict):
    print("\n---------------------------------------------")
    print(f"{'Name':15} {'Marks':10} {'Grade'}")
    print("---------------------------------------------")

    for name in marks_dict:
        print(f"{name:15} {marks_dict[name]:10} {grades_dict[name]}")

    print("---------------------------------------------\n")


def main():
    print("\n==============================")
    print("   GRADEBOOK ANALYZER v1.0   ")
    print("==============================")
    print("1. Manual Entry")
    print("2. Load from CSV")
    print("3. Exit")

    while True:
        choice = input("\nChoose an option (1/2/3): ")

        if choice == "1":
            marks = manual_entry()

        elif choice == "2":
            marks = load_from_csv()

        elif choice == "3":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")
            continue

        # Continue only if marks exist
        if not marks:
            print("No data available. Try again.")
            continue

        # STATISTICS
        avg = calculate_average(marks)
        med = calculate_median(marks)
        max_score = find_max_score(marks)
        min_score = find_min_score(marks)

        # GRADES
        grades = assign_grades(marks)
        distribution = grade_distribution(grades)

        # PASS/FAIL
        passed, failed = pass_fail_lists(marks)

        # OUTPUT
        print("\n===== ANALYSIS SUMMARY =====")
        print(f"Average Score   : {avg:.2f}")
        print(f"Median Score    : {med}")
        print(f"Highest Score   : {max_score}")
        print(f"Lowest Score    : {min_score}")

        print("\nGrade Distribution:")
        for g, count in distribution.items():
            print(f"{g}: {count} students")

        print("\nPassed Students:", passed)
        print("Failed Students:", failed)

        print_table(marks, grades)

        # repeat the loop
        print("1. Run Again")
        print("2. Exit")
        again = input("Enter choice: ")

        if again != "1":
            print("Exiting... Goodbye!")
            break

if __name__ == "__main__":
    main()
