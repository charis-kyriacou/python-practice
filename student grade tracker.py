import json

student_grades = {}

def main():
    load_file()
    x=0

    while x < 5:
        student_grades[int(input("grade"))] = input("name")
        x = x+1
        save_file()

    print(student_grades)


def save_file():
    with open("student_grades.json", "w") as f:
        json.dump(student_grades, f)

def load_file():
    try:
        with open("student_grades.json") as f:
            global student_grades
            student_grades = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        pass

main()