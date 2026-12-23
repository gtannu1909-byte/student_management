from datetime import datetime

COLLEGE = "TANNU INSTITUTE OF TECHNOLOGY"
LINE = "=" * 65

# Tuples: fixed values
GENDERS = ("Male", "Female", "Other")
CATEGORIES = ("General", "OBC", "SC", "ST", "EWS")

# Dictionary: course -> (duration in years, fee per semester)
COURSES = {
    "BCA": (3, 25000),
    "BBA": (3, 22000),
    "B.Tech": (4, 55000),
    "MCA": (2, 35000),
}

students = {}      # roll number -> student details (dict)
faculty = []       # list of faculty (dicts)
mobiles = set()    # set: no duplicate mobile numbers


def title(text):
    print("\n" + LINE)
    print(text.center(65))
    print(LINE)


def ask(label):
    while True:
        value = input(label + ": ").strip()
        if value:
            return value
        print("This field is required.")


def ask_number(label):
    while True:
        value = ask(label)
        if value.isdecimal():
            return int(value)
        print("Enter numbers only.")


def ask_date(label):
    while True:
        value = ask(label + " (DD-MM-YYYY)")
        try:
            datetime.strptime(value, "%d-%m-%Y")
            return value
        except ValueError:
            print("Invalid date.")


def ask_mobile(label):
    while True:
        value = ask(label)
        if value.isdecimal() and len(value) == 10:
            return value
        print("Enter a 10 digit number.")


def choose(label, options):
    options = list(options)
    print("\n" + label + ":")
    for i, item in enumerate(options, 1):
        print(f"  {i}. {item}")
    while True:
        number = ask_number("Select")
        if 1 <= number <= len(options):
            return options[number - 1]
        print("Wrong choice.")


def show_student(roll):
    s = students[roll]
    print("-" * 65)
    print("Roll No:", roll)
    for key, value in s.items():
        if key == "Paid Semesters":
            value = sorted(value) if value else "None"
        print(f"{key}: {value}")


def view_students():
    title("STUDENT RECORDS DIRECTORY")
    if not students:
        print("No students enrolled yet.")
    for roll in students:
        show_student(roll)


def admission():
    title("COLLEGE ADMISSION APPLICATION FORM")

    print("\n--- Course and Session Details ---")
    course = choose("Course Applied For", COURSES)
    years = COURSES[course][0]
    start = ask_number("Session Start Year (e.g. 2026)")
    while not 2000 <= start <= 2100:
        start = ask_number("Enter a valid year")
    admission_date = ask_date("Admission Date")

    print("\n--- Personal Details ---")
    name = ask("Student Name")
    father = ask("Father's Name")
    mother = ask("Mother's Name")
    dob = ask_date("Date of Birth")
    gender = choose("Gender", GENDERS)
    category = choose("Category", CATEGORIES)

    print("\n--- Contact Details ---")
    mobile = ask_mobile("Mobile Number")
    if mobile in mobiles:
        print("This mobile number is already registered. Admission cancelled.")
        return
    email = ask("Email ID")
    address = ask("Permanent Address")

    print("\n--- Previous Education ---")
    board = ask("12th Board")
    passing_year = ask_number("12th Passing Year")
    percentage = ask("12th Percentage")

    roll = f"TIT{start}{len(students) + 1:03d}"
    students[roll] = {
        "Name": name,
        "Father's Name": father,
        "Mother's Name": mother,
        "Date of Birth": dob,
        "Gender": gender,
        "Category": category,
        "Mobile": mobile,
        "Email": email,
        "Address": address,
        "12th Details": (board, passing_year, percentage),
        "Course": course,
        "Session": f"{start}-{start + years}",
        "Admission Date": admission_date,
        "Course Duration": f"{years} years ({years * 2} semesters)",
        "Course Ends": f"June {start + years}",
        "Paid Semesters": set(),
    }
    mobiles.add(mobile)
    print("\nAdmission successful! Roll No:", roll)


def pay_fee():
    title("SEMESTER FEE PAYMENT DESK")
    roll = ask("Roll No").upper()
    if roll not in students:
        print("Student not found.")
        return
    s = students[roll]
    years, fee = COURSES[s["Course"]]
    semester = ask_number(f"Semester (1-{years * 2})")
    if not 1 <= semester <= years * 2:
        print("Invalid semester.")
    elif semester in s["Paid Semesters"]:
        print("Fee already paid for this semester.")
    else:
        s["Paid Semesters"].add(semester)
        title("FEE RECEIPT")
        print("College :", COLLEGE)
        print("Date    :", datetime.now().strftime("%d-%m-%Y"))
        print("Roll No :", roll)
        print("Name    :", s["Name"])
        print("Course  :", s["Course"], "| Session:", s["Session"])
        print("Semester:", semester)
        print("Amount  : Rs.", fee)
        print("Status  : PAID")


def view_faculty():
    title("FACULTY DIRECTORY AND SUBJECT ALLOCATION")
    if not faculty:
        print("No faculty added yet.")
    for f in faculty:
        print(f"{f['ID']} | {f['Name']} | {f['Department']} | "
              f"{f['Subject']} | Rs. {f['Salary']}")


def add_faculty():
    title("ADD FACULTY MEMBER")
    faculty.append({
        "ID": f"FAC{len(faculty) + 1:03d}",
        "Name": ask("Faculty Name"),
        "Department": ask("Department"),
        "Subject": ask("Subject"),
        "Joining Date": ask_date("Joining Date"),
        "Salary": ask_number("Monthly Salary"),
        "Paid Months": set(),
    })
    print("Faculty added. ID:", faculty[-1]["ID"])


def search_student():
    title("SEARCH STUDENT PROFILE")
    text = ask("Enter Roll No or Name").lower()
    found = False
    for roll, s in students.items():
        if text == roll.lower() or text in s["Name"].lower():
            show_student(roll)
            found = True
    if not found:
        print("No matching student.")


def analytics():
    title("FINANCIAL AND ACADEMIC ANALYTICS")
    collected = 0
    for s in students.values():
        collected += len(s["Paid Semesters"]) * COURSES[s["Course"]][1]
    paid_salary = sum(len(f["Paid Months"]) * f["Salary"] for f in faculty)
    print("Total Students     :", len(students))
    print("Total Faculty      :", len(faculty))
    print("Fee Collected      : Rs.", collected)
    print("Salary Paid        : Rs.", paid_salary)
    print("Balance            : Rs.", collected - paid_salary)
    for course in COURSES:
        count = sum(1 for s in students.values() if s["Course"] == course)
        print(f"{course} students: {count}")


def pay_salary():
    title("FACULTY SALARY DESK")
    faculty_id = ask("Faculty ID").upper()
    for f in faculty:
        if f["ID"] == faculty_id:
            month = ask_date("Any date of salary month")[3:]
            if month in f["Paid Months"]:
                print("Salary already paid for", month)
            else:
                f["Paid Months"].add(month)
                print(f"Rs. {f['Salary']} paid to {f['Name']} for {month}")
            return
    print("Faculty not found.")


def main():
    actions = {
        "1": view_students,
        "2": admission,
        "3": pay_fee,
        "4": view_faculty,
        "5": add_faculty,
        "6": search_student,
        "7": analytics,
        "8": pay_salary,
    }
    while True:
        title(COLLEGE + " - CAMPUS ERP PORTAL (CLI)")
        print(">> CENTRAL CAMPUS ADMINISTRATION GATEWAY")
        print(f"Enrolled Students: {len(students)} | Academic Faculty: {len(faculty)}")
        print("-" * 65)
        print("[1] View Complete Student Records Directory")
        print("[2] Register / Enroll New Student Admission")
        print("[3] Student Semester Fee Payment Desk & Receipt")
        print("[4] View Faculty Directory & Subject Allocation")
        print("[5] Add New Academic Faculty Member")
        print("[6] Search Student Profile (by Roll No or Name)")
        print("[7] College Financial & Academic Analytics")
        print("[8] Faculty Salary Payment")
        print("[9] Exit System")
        print("-" * 65)
        choice = input("Enter your choice [1-9]: ").strip()
        if choice == "9":
            print("Thank you! Exiting system.")
            break
        elif choice in actions:
            actions[choice]()
            input("\nPress Enter to continue...")
        else:
            print("Invalid choice.")


main()
