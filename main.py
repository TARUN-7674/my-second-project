import json
from pathlib import Path


students = []
DATA_FILE = Path(__file__).with_name("students.json")


def load_students():
	global students
	try:
		with DATA_FILE.open("r", encoding="utf-8") as file:
			students = json.load(file)
	except FileNotFoundError:
		students = []
	except (json.JSONDecodeError, OSError):
		students = []


def save_students():
	with DATA_FILE.open("w", encoding="utf-8") as file:
		json.dump(students, file, indent=2)


def add_student():
	student_id = int(input("Enter the ID: "))
	if any(student["ID"] == student_id for student in students):
		print("A student with that ID already exists.")
		return
	name = input("Enter the student name: ")
	age = int(input("Enter the age: "))
	marks = float(input("Enter the marks: "))
	students.append({"ID": student_id, "Name": name, "Age": age, "Marks": marks})
	save_students()
	print("Student added successfully.")


def view_students():
	if not students:
		print("No students found in records.")
		return
	for student in students:
		print("\nStudent Details")
		print("ID:", student["ID"])
		print("Name:", student["Name"])
		print("Age:", student["Age"])
		print("Marks:", student["Marks"])


def search_student():
	search_id = int(input("Enter the ID to search: "))
	for student in students:
		if student["ID"] == search_id:
			print("\nStudent found")
			print("ID:", student["ID"])
			print("Name:", student["Name"])
			print("Age:", student["Age"])
			print("Marks:", student["Marks"])
			return
	print("Student not found.")


def update_student():
	update_id = int(input("Enter the student ID to update: "))
	for student in students:
		if student["ID"] == update_id:
			student["Name"] = input("Enter the updated name: ")
			student["Age"] = int(input("Enter the updated age: "))
			student["Marks"] = float(input("Enter the updated marks: "))
			save_students()
			print("Student details updated successfully.")
			return
	print("Student not found.")


def delete_student():
	delete_id = int(input("Enter the student ID to delete: "))
	for student in students:
		if student["ID"] == delete_id:
			students.remove(student)
			save_students()
			print("Student deleted successfully.")
			return
	print("Student not found.")


def menu():
	while True:
		print("\n1. Add Student")
		print("2. View Students")
		print("3. Search Student")
		print("4. Update Student")
		print("5. Delete Student")
		print("6. Exit")
		choice = input("Enter your choice: ").strip()
		if choice == "1":
			add_student()
		elif choice == "2":
			view_students()
		elif choice == "3":
			search_student()
		elif choice == "4":
			update_student()
		elif choice == "5":
			delete_student()
		elif choice == "6":
			print("Thank you for using the application.")
			break
		else:
			print("Invalid choice. Try again.")


if __name__ == "__main__":
	load_students()
	menu()
