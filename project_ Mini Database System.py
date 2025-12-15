import json


class StudentDatabase:
    """A simple database to manage student records"""

    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = {}
        self.load_data()

    def load_data(self):
        """Load data from file"""
        try:
            with open(self.filename, 'r') as file:
                self.students = json.load(file)
            print(f"✅ Loaded {len(self.students)} students from file")
        except FileNotFoundError:
            print("📂 Creating new database")
            self.students = {}

    def save_data(self):
        """Save data to file"""
        with open(self.filename, 'w') as file:
            json.dump(self.students, file, indent=2)
        print("💾 Data saved!")

    def add_student(self, student_id, name, age, grade):
        """Add a new student"""
        if student_id in self.students:
            print("❌ Student ID already exists!")
            return False

        self.students[student_id] = {
            "name": name,
            "age": age,
            "grade": grade
        }
        print(f"✅ Added {name} successfully!")
        return True

    def view_student(self, student_id):
        """View one student's info"""
        if student_id not in self.students:
            print("❌ Student not found!")
            return

        student = self.students[student_id]
        print("\n" + "=" * 40)
        print(f"Student ID: {student_id}")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Grade: {student['grade']}")
        print("=" * 40)

    def view_all_students(self):
        """View all students"""
        if not self.students:
            print("📭 No students in database!")
            return

        print("\n" + "=" * 60)
        print(f"{'ID':<10} {'Name':<20} {'Age':<5} {'Grade':<10}")
        print("-" * 60)

        for student_id, info in self.students.items():
            print(f"{student_id:<10} {info['name']:<20} {info['age']:<5} {info['grade']:<10}")

        print("=" * 60)
        print(f"Total Students: {len(self.students)}")

    def update_student(self, student_id):
        """Update student information"""
        if student_id not in self.students:
            print("❌ Student not found!")
            return

        print(f"\nUpdating {self.students[student_id]['name']}")
        print("(Press Enter to keep current value)")

        # Get new values
        name = input(f"New name [{self.students[student_id]['name']}]: ")
        age = input(f"New age [{self.students[student_id]['age']}]: ")
        grade = input(f"New grade [{self.students[student_id]['grade']}]: ")

        # Update only if new value provided
        if name:
            self.students[student_id]['name'] = name
        if age:
            self.students[student_id]['age'] = int(age)
        if grade:
            self.students[student_id]['grade'] = grade

        print("✅ Student updated!")

    def delete_student(self, student_id):
        """Delete a student"""
        if student_id not in self.students:
            print("❌ Student not found!")
            return

        name = self.students[student_id]['name']
        confirm = input(f"Delete {name}? (yes/no): ").lower()

        if confirm == "yes":
            del self.students[student_id]
            print(f"✅ Deleted {name}")
        else:
            print("❌ Deletion cancelled")

    def search_by_name(self, name):
        """Search for students by name"""
        found = []
        for student_id, info in self.students.items():
            if name.lower() in info['name'].lower():
                found.append((student_id, info))

        if not found:
            print(f"❌ No students found with name containing '{name}'")
            return

        print(f"\n🔍 Found {len(found)} student(s):")
        for student_id, info in found:
            print(f"  {student_id}: {info['name']} (Age: {info['age']}, Grade: {info['grade']})")


def show_menu():
    """Display the menu"""
    print("\n" + "=" * 40)
    print("📚 STUDENT DATABASE SYSTEM 📚")
    print("=" * 40)
    print("1. Add new student")
    print("2. View student by ID")
    print("3. View all students")
    print("4. Update student")
    print("5. Delete student")
    print("6. Search by name")
    print("7. Save and exit")
    print("=" * 40)


def main():
    """Main program"""
    db = StudentDatabase()

    while True:
        show_menu()
        choice = input("Choose option (1-7): ")

        if choice == "1":
            # Add student
            student_id = input("Student ID: ")
            name = input("Name: ")
            age = int(input("Age: "))
            grade = input("Grade (A/B/C/D/F): ")
            db.add_student(student_id, name, age, grade)

        elif choice == "2":
            # View one student
            student_id = input("Enter student ID: ")
            db.view_student(student_id)

        elif choice == "3":
            # View all
            db.view_all_students()

        elif choice == "4":
            # Update student
            student_id = input("Enter student ID to update: ")
            db.update_student(student_id)

        elif choice == "5":
            # Delete student
            student_id = input("Enter student ID to delete: ")
            db.delete_student(student_id)

        elif choice == "6":
            # Search
            name = input("Enter name to search: ")
            db.search_by_name(name)

        elif choice == "7":
            # Exit
            db.save_data()
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid option! Try again.")


# Run the program
if __name__ == "__main__":
    main()