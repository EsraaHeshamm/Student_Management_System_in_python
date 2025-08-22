
DATA_FILE = "students.txt"
students = {}

def load_data():
    # Ensure file exists
    f = open(DATA_FILE, "a")
    f.close()

    # Open for reading
    f = open(DATA_FILE, "r")
    lines = f.readlines()
    f.close()

    for line in lines:
        # Remove labels and clean up the line
        clean_line = line.replace("Student ID: ", "").replace("Student Name: ", "").replace("Age: ", "").replace("Courses: ", "")
        parts = clean_line.strip().split(", ")   
        if len(parts) >= 4:
            ID, name, age, *courses = parts
            students[ID] = {
                "name": name,
                "age": int(age),
                "courses": tuple(courses)
            }

def save_data():
    f = open(DATA_FILE, "w")
    for ID, data in students.items():
        courses_str = ", ".join(data["courses"])
        f.write(
            f"Student ID: {ID}, "
            f"Student Name: {data['name']}, "
            f"Age: {data['age']}, "
            f"Courses: {courses_str}\n"
        )
    f.close()
def add_student():
    ID = input("Enter ID to Add Student: ")
    if ID in students:
        print("Student already exists!")
        return
    name = input("Enter Name: ")
    age = int(input("Enter Student Age: "))
    courses_input = input("Enter courses (comma separated): ")
    courses = tuple(course for course in courses_input.split(","))
    students[ID] = {
        "name": name,
        "age": age,
        "courses": courses   
    }
    print("Student added successfully!")
    
def view_students():
 if not students:
     print("No Students Found")
     return
 else:
      print(" All Students Data")
      for ID,Data in students.items():
       print(f"ID: {ID}, Name: {Data['name']}, Age: {Data['age']}, Courses: {', '.join(Data['courses'])}")

         
def search():
    if not students:
     print("No Students Found")
     return
    student_info=input("Enter student ID or Name to search:").lower()
    found=False
    for ID ,Data in students.items():
        if student_info == ID or student_info == Data['name'].lower():
          print(f"ID: {ID}, Name: {Data['name']}, Age: {Data['age']}, Courses: {', '.join(Data['courses'])}")
          found=True
    if not found:
         print("Student not Found")
         
         
def update_data():
 if not students:
  print("No Students Found")
  return
 ID = input("Enter student ID to update Data: ")
 if ID not in students:
  print("Student not found")
  return
 student = students[ID]
 print("Student Current Data:")
 print(f"ID: {ID}, Name: {student['name']}, Age: {student['age']}, Courses: {', '.join(student['courses'])}")
 print("1. Change Name")
 print("2. Change Age")
 print("3. Add Course")
 print("4. Remove Course")
 choice = input("Choose an option: ")
 courses = set(student["courses"])
 if choice == "1":
        student["name"] = input("Enter new name: ")
        print("Name updated successfully!")
 elif choice == "2":
        student["age"] = int(input("Enter new age: "))
        print("Age updated successfully!")
 elif choice == "3":
        new_course = input("Enter course to add: ").strip()
        courses.add(new_course)   
        print("Course added successfully!")
 elif choice == "4":
        remove_course = input("Enter course to remove: ").strip()
        if remove_course in courses:
            courses.remove(remove_course)  
            print("Course removed successfully!")
        else:
            print("Course not found.")
 else:
        print("Invalid choice")
 student["courses"] = tuple(courses)
 print(f"Updated Data → ID: {ID}, Name: {student['name']}, Age: {student['age']}, Courses: {', '.join(student['courses'])}")

def delet_student():
 if not students:
  print("No Students Found")
  return
 ID = input("Enter student ID to delet student: ")
 if ID in students:
  del(students[ID])
  print("student deleted successfully!")
 else:
  print("Student not found")
  
def main():
    load_data()
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Save & Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search()
        elif choice == "4":
            update_data()
        elif choice == "5":
            delet_student()
        elif choice == "6":
            save_data()
            print("Data saved. Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")



main()

