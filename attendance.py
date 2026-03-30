import csv
from datetime import datetime

STUDENTS_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"


# ------------------ Add Student ------------------
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")

    with open(STUDENTS_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([roll, name])

    print("Student added successfully!")


# ------------------ Mark Attendance ------------------
def mark_attendance():
    today = datetime.now().strftime("%Y-%m-%d")

    try:
        with open(STUDENTS_FILE, "r") as f:
            students = list(csv.reader(f))
    except FileNotFoundError:
        print("No students found! Please add students first.")
        return

    with open(ATTENDANCE_FILE, "a", newline="") as f:
        writer = csv.writer(f)

        print("\nMark Attendance:")
        for roll, name in students:
            status = input(f"{roll} - {name} (P/A): ").upper()
            if status not in ["P", "A"]:
                status = "A"

            writer.writerow([today, roll, name, status])

    print("Attendance marked for today!")


# ------------------ View Attendance ------------------
def view_attendance():
    print("\n--- Attendance Records ---\n")

    try:
        with open(ATTENDANCE_FILE, "r") as file:
            rows = file.readlines()

            print(f"{'Roll No':<10} {'Name':<15} {'Status':<10} {'Date'}")
            print("-" * 50)

            for row in rows:
                date, roll, name, status = row.strip().split(",")
                print(f"{roll:<10} {name:<15} {status:<10} {date}")

    except FileNotFoundError:
        print("No attendance records found!")


# ------------------ Menu ------------------
def menu():
    while True:
        print("\n===== Attendance System =====")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. View Attendance")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_attendance()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


# ------------------ Run Program ------------------
menu()