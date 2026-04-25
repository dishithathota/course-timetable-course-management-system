courses = []
faculty = []
timetable = []


# ------------------ COURSE FUNCTIONS ------------------ #
def add_course():
    code = input("Enter course code: ").upper()
    name = input("Enter course name: ")

    try:
        credits = int(input("Enter credits: "))
    except ValueError:
        print("Credits must be a number!")
        return

    # Check duplicate
    for c in courses:
        if c["code"] == code:
            print("Course already exists!")
            return

    courses.append({
        "code": code,
        "name": name,
        "credits": credits
    })

    print("Course added successfully!")


def view_courses():
    if not courses:
        print("No courses available")
    else:
        print("\nCourse Details:")
        for c in courses:
            print(f"{c['code']} - {c['name']} - {c['credits']} credits")


# ------------------ FACULTY FUNCTIONS ------------------ #
def add_faculty():
    fid = input("Enter faculty ID: ").upper()
    name = input("Enter faculty name: ")

    # Check duplicate
    for f in faculty:
        if f["id"] == fid:
            print("Faculty already exists!")
            return

    faculty.append({
        "id": fid,
        "name": name
    })

    print("Faculty added successfully!")


# ------------------ TIMETABLE FUNCTIONS ------------------ #
def generate_timetable():
    course = input("Enter course code: ").upper()
    fac = input("Enter faculty ID: ").upper()
    room = input("Enter room number: ")
    day = input("Enter day: ").capitalize()
    time = input("Enter time slot: ")

    # Validate course
    if not any(c["code"] == course for c in courses):
        print("Invalid course code!")
        return

    # Validate faculty
    if not any(f["id"] == fac for f in faculty):
        print("Invalid faculty ID!")
        return

    # Conflict checking
    for t in timetable:
        if t["day"] == day and t["time"] == time:
            if t["faculty"] == fac:
                print("Conflict! Faculty already assigned at this time.")
                return
            if t["room"] == room:
                print("Conflict! Room already occupied at this time.")
                return

    timetable.append({
        "course": course,
        "faculty": fac,
        "room": room,
        "day": day,
        "time": time
    })

    print("Timetable generated successfully!")


def view_timetable():
    if not timetable:
        print("No timetable available")
    else:
        print("\nTimetable:")
        for t in timetable:
            print(f"{t['day']} {t['time']} | Course: {t['course']} | Faculty: {t['faculty']} | Room: {t['room']}")


# ------------------ MAIN MENU ------------------ #
def main():
    while True:
        print("\n--- Course Timetable & Course Management System ---")
        print("1. Add Course")
        print("2. View Courses")
        print("3. Add Faculty")
        print("4. Generate Timetable")
        print("5. View Timetable")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_course()
        elif choice == "2":
            view_courses()
        elif choice == "3":
            add_faculty()
        elif choice == "4":
            generate_timetable()
        elif choice == "5":
            view_timetable()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice")


# Run program
main()