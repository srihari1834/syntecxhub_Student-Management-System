import json
import os

DATA_FILE = "students.json"


class Student:
    def __init__(self, name: str, student_id: str, grade: float):
        self.name = name
        self.student_id = student_id
        self.grade = grade

    def to_dict(self):
        return {
            "name": self.name,
            "student_id": self.student_id,
            "grade": self.grade
        }

    @staticmethod
    def from_dict(data: dict):
        return Student(data["name"], data["student_id"], data["grade"])


class StudentManager:
    def __init__(self, file_path=DATA_FILE):
        self.file_path = file_path
        self.students = []
        self.load()

    
    def load(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, "r") as f:
                data = json.load(f)
                self.students = [Student.from_dict(s) for s in data]
        else:
            self.students = []

    def save(self):
        with open(self.file_path, "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=4)

    
    def add_student(self, student: Student):
        if any(s.student_id == student.student_id for s in self.students):
            print("❌ Error: Student ID must be unique.")
            return
        self.students.append(student)
        self.save()
        print("✔ Student added successfully.")

    def update_student(self, student_id: str, name=None, grade=None):
        for s in self.students:
            if s.student_id == student_id:
                if name:
                    s.name = name
                if grade is not None:
                    s.grade = grade
                self.save()
                print("✔ Student updated successfully.")
                return
        print("❌ Error: Student not found.")

    def delete_student(self, student_id: str):
        before = len(self.students)
        self.students = [s for s in self.students if s.student_id != student_id]
        if len(self.students) < before:
            self.save()
            print("✔ Student deleted successfully.")
        else:
            print("❌ Error: Student not found.")

    def list_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\n===== Student Records =====")
        print(f"{'ID':<10} {'Name':<20} {'Grade':<10}")
        print("-" * 40)

        for s in self.students:
            print(f"{s.student_id:<10} {s.name:<20} {s.grade:<10}")

        print("-" * 40)



def main():
    manager = StudentManager()

    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Name: ")
            sid = input("ID: ")
            grade = float(input("Grade: "))
            manager.add_student(Student(name, sid, grade))

        elif choice == "2":
            sid = input("Enter ID to update: ")
            name = input("New name (leave blank to skip): ")
            grade_in = input("New grade (leave blank to skip): ")
            grade = float(grade_in) if grade_in else None
            manager.update_student(sid, name if name else None, grade)

        elif choice == "3":
            sid = input("Enter ID to delete: ")
            manager.delete_student(sid)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("Goodbye!")
            break
