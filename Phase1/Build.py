def main():
    students = [
        {
            "id": 1,
            "name": "Alice Johnson",
            "age": 16,
            "grade": "10th",
            "subjects": {"Math": 88, "Science": 92, "English": 85},
            "attendance": ["2025-08-01", "2025-08-02", "2025-08-05"],
        },
        {
            "id": 2,
            "name": "Rahul Mehta",
            "age": 17,
            "grade": "11th",
            "subjects": {"Math": 78, "Physics": 91, "Chemistry": 84},
            "attendance": ["2025-08-01", "2025-08-03"],
        },
        {
            "id": 3,
            "name": "Sakura Tanaka",
            "age": 15,
            "grade": "9th",
            "subjects": {"Math": 95, "Science": 89, "History": 90},
            "attendance": ["2025-08-02", "2025-08-04", "2025-08-05"],
        },
        {
            "id": 4,
            "name": "John Doe",
            "age": 16,
            "grade": "10th",
            "subjects": {"Math": 80, "Science": 85, "History": 78},
            "attendance": ["2025-08-10"],
        },
    ]   # our database (list of dicts)

    while True:
        print("\n===== Student Record System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Delete Student by ID")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            # Add student
            student_id = int(input("Enter ID: "))
            name = input("Enter name: ")
            age = int(input("Enter age: "))
            grade = input("Enter grade: ")
            subjects = {}
            subjects["Math"] = float(input("Enter marks in Math: "))
            subjects["Science"] = float(input("Enter marks in Science: "))
            subjects["History"] = float(input("Enter marks in History: "))
            attendance = []
            attendance.append(input("Enter attendance date (YYYY-MM-DD): "))

            newStudent = {
                "id": student_id,
                "name": name,
                "age": age,
                "grade": grade,
                "subjects": subjects,
                "attendance": attendance,
            }
            students.append(newStudent)
            print("Student added successfully!")

        elif choice == "2":
            # View all students
            if not students:
                print("No records found.")
            else:
                for s in students:
                    print(s)

        elif choice == "3":
            # Search student by ID
            search_id = int(input("Enter student ID: "))
            found = False
            for s in students:
                if s["id"] == search_id:
                    print("Record found:", s)
                    found = True
                    break
            if not found:
                print("Student not found.")

        elif choice == "4":
            # Delete student by ID
            del_id = int(input("Enter student ID to delete: "))
            for s in students:
                if s["id"] == del_id:
                    students.remove(s)
                    print("Student deleted successfully!")
                    break
            else:
                print("Student not found.")

        elif choice == "5":
            print("Exiting program... Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

main()