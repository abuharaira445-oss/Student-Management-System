import sqlite3
from datetime import datetime
con = sqlite3.connect("SMS.db")
c = con.cursor()
c.execute("""
          CREATE TABLE IF NOT EXISTS STUDENTS (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          name TEXT,
          dob TEXT,
          gender TEXT,
          address TEXT,
          email TEXT UNIQUE,
          phone INTEGER,
          course_id INTEGER,
          enrollment_date TEXT,
          status TEXT DEFAULT 'Active',
          fees_paid REAL DEFAULT 0,
          fees_due REAL DEFAULT 0
          )
""")
con.commit()
c.execute("""
          CREATE TABLE IF NOT EXISTS COURSES (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          course_name TEXT NOT NULL,
          teacher_id INTEGER,
          fee REAL,
          status TEXT DEFAULT 'Active'
          )
""")
con.commit()
c.execute("""
          CREATE TABLE IF NOT EXISTS ENROLLMENTS (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          student_id INTEGER,
          course_id INTEGER,
          enroll_date TEXT,
          status TEXT DEFAULT 'Active',
          grade TEXT
          )
""")
con.commit()
con.commit()
c.execute("""
          CREATE TABLE IF NOT EXISTS FEES (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          student_id INTEGER NOT NULL ,
          course_id INTEGER,
          amount_paid REAL NOT NULL,
          amount_due REAL,
          payment_date TEXT,
          status TEXT DEFAULT 'Pending'
          )
""")
con.commit()
c.execute("""
          CREATE TABLE IF NOT EXISTS ATTENDANCE (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          student_id INTEGER NOT NULL ,
          course_id INTEGER NOT NULL,
          date TEXT NOT NULL,
          status TEXT NOT NULL
          )
""")
con.commit()
def add_new_student():
    name = input("Enter Student Name: ")
    dob = input("Enter Student Date Of Birth: ")
    gender = input("Enter Student Gender: ")
    address = input("Enter Student Address: ")
    email = input("Enter Student Email: ")
    phone = input("Enter Student Phone No: ")
    courseid = input("Enter Student Course ID: ")
    enrollmentdate = input("Enter Student Enrollment Date: ")
    feespaid = input("Enter Fees Paid: ")
    feesdue = input("Enter Fees Due: ")
    c.execute("""
                INSERT INTO STUDENTS (name, dob, gender, address, email, phone, course_id, enrollment_date,
                fees_paid, fees_due) VALUES (?,?,?,?,?,?,?,?,?,?)
                """, (name,dob,gender,address,email,phone,courseid,enrollmentdate,feespaid,feesdue))
    con.commit()
    con.close()
def delete_a_record():
        deleteid = int(input("Enter ID Of The Record You Want To Delete: "))
        c.execute("DELETE FROM STUDENTS WHERE rowid = (?)", (deleteid,))
        con.commit()
        con.close()
def show_all_students():
   c.execute("SELECT * FROM STUDENTS")
   rows = c.fetchall()
   print(f"{'ID:':<3} {'Name:':<15} {'DOB:':<12} {'Gender:':<10} {'Course ID:':<10}")
   print("-" * 60)
   for row in rows:
    print(f"{row[0]:<3} {row[1]:<15} {row[2]:<13} {row[3]:<12} {row[7]:<10}")
   print(f"\n{'Address:':<20} {'Email:':<25} {'Phone:':<15} {'Fees Paid:':<11} {'Fees Due:':<10}")
   print("-" * 90)
   for row in rows:
    print(f"{row[4]:<20} {row[5]:<25} {row[6]:<16} {row[10]:<11} {row[11]:<10}")
c.execute("""
          CREATE TABLE IF NOT EXISTS COURSES (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          course_name TEXT
          )
""")
con.commit()
c.execute("""INSERT INTO Courses (course_name)
VALUES 
('FSc Pre-Medical'),
('FSc Pre-Engineering'),
('ICS'),
('I.Com'),
('F.A IT'),
('F.A')""")
con.commit
con.close
def show_course_stats():
    c.execute("""
    SELECT c.course_name, COUNT(s.id) AS enrolled_students
    FROM COURSES c
    LEFT JOIN STUDENTS s ON c.id = s.course_id
    GROUP BY c.course_name
    ORDER BY c.id
    """)
    
    for course, count in c.fetchall():
        print(f"{course}: {count} Students Enrolled")
c.execute("""
CREATE TABLE IF NOT EXISTS receipts (
    id INTEGER PRIMARY KEY AUTOINCREMENT
)
""")
con.commit()
def generate_receipt_no():
    c.execute("INSERT INTO receipts DEFAULT VALUES")
    con.commit()
    receipt_no = c.lastrowid
    return receipt_no
current_date = datetime.now().strftime("%Y-%m-%d")
def course_for_feesubmi():
    c.execute("SELECT id, course_name FROM COURSES")
    courses = {row[0]: row[1] for row in c.fetchall()}
    c.execute("SELECT id, name, course_id FROM STUDENTS")
    students = c.fetchall()
    for s in students:
        student_id, student_name, course_id = s
        course_name = courses.get(course_id, "Unknown Course")
        return course_name
def fee_submission():
    feeid = int(input("Enter Student ID: "))
    add_fee = int(input("Enter Amount You Want To Submit: "))
    c.execute("SELECT fees_paid FROM STUDENTS WHERE rowid = ?", (feeid,))
    oldfee = c.fetchone()[0]
    newfee = oldfee + add_fee
    c.execute("UPDATE STUDENTS SET fees_paid = ? WHERE rowid = ?", (newfee, feeid))
    con.commit()
    c.execute("SELECT fees_paid FROM STUDENTS WHERE rowid = ?", (feeid,))
    newfeeshowed = c.fetchone()[0]
    con.commit()
    c.execute("SELECT fees_due FROM STUDENTS WHERE rowid = ?", (feeid,))
    oldduefee = c.fetchone()[0]
    newduefee = oldduefee - add_fee
    c.execute("UPDATE STUDENTS SET fees_due = ? WHERE rowid = ?", (newduefee, feeid))
    con.commit()
    c.execute("SELECT fees_due FROM STUDENTS WHERE rowid = ?", (feeid,))
    newfeesduehowed = c.fetchone()[0]
    con.commit()
    c.execute("SELECT name FROM STUDENTS WHERE rowid = ?", (feeid,))
    name = c.fetchone()[0]
    con.commit()
    c.execute("SELECT id FROM STUDENTS WHERE rowid = ?", (feeid,))
    rollno = c.fetchone()[0]
    con.commit()
    total_fee = oldfee + oldduefee
    print(f"""{'-' * 50}
              AH Science Of College
               Fee Payment Receipt
{'-' * 50}
Receipt No: 2025-{generate_receipt_no()}
Date: {current_date}
Student Name: {name}
Roll No: {rollno}-CS-2025
Course: {course_for_feesubmi()}
Total Fee: {total_fee}
Amount Paid: {newfeeshowed}
Due Amount: {newfeesduehowed}
Payment Method: Cash
{'-' * 50}
Please Keep This Receipt For Your Records.
For Any Queries, Contact The Accounts Office.
Receipt Is Computerized, Sign/Stamp Not Required
""")
    con.close()
c.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    rollno INTEGER,
    status text,
    date text
)
""")
con.commit()
def view_attendance_history():
        rollno = input(("Enter Student Roll No: "))
        c.execute("SELECT * FROM attendance WHERE rollno = ?", (rollno,))
        rows = c.fetchall()
        print("Roll No:" + "  Status:" + "  Date:")
        for row in rows:
           print(f"   {row[0]}.     {row[1]}  {row[2]}")
def mark_attendance():
        rollno = int(input("Enter Student's Roll No: "))
        status = input("Present, Absent, Late: ")
        date = input("Enter Date: ")
        c.execute("INSERT INTO attendance (rollno,status,date) VALUES (?,?,?)", (rollno,status,date))
        con.commit()
        c.execute("SELECT name FROM STUDENTS WHERE rowid = ?", (rollno,))
        con.commit()
        name = c.fetchone()[0]
        print(f"{name} Marked {status} On {date}")
def attendance_summary(rollno):
    c.execute("SELECT status FROM attendance WHERE rollno = ?", (rollno,))
    records = [r[0].lower() for r in c.fetchall()]
    if not records:
        print("No attendance records found for this roll number.")
        return
    total = len(records)
    present = records.count("present")
    absent = records.count("absent")
    late = records.count("late")
    percent_present = (present / total) * 100
    percent_absent = (absent / total) * 100
    percent_late = (late / total) * 100
    print(f"Attendance Summary for Roll No: {rollno}")
    print("-" * 35)
    print(f"Present: {present} ({percent_present:.2f}%)")
    print(f"Absent: {absent} ({percent_absent:.2f}%)")
    print(f"Late: {late} ({percent_late:.2f}%)")
# Table For Teachers Management
c.execute("""
CREATE TABLE IF NOT EXISTS teachers (
    teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone_number TEXT,
    gender TEXT,
    date_of_birth DATE,
    address TEXT,
    qualification TEXT,
    subject_specialization TEXT,
    salary REAL,
    status TEXT DEFAULT 'Active'
)
""")
con.commit()
# Function For Adding A New Teacher:
def add_new_teacher():
    name = input("Enter Name: ")
    email =  input("Enter Email: ")
    phoneno = input("Enter Phone No: ")
    gender = input("Enter Gender: ")
    dob = input("Enter Date Of Birth: ")
    address = input("Enter Address: ")
    qualification = input("Enter Qualification: ")
    subject = input("Enter Subject: ")
    salary = input("Enter Salary: ")
    c.execute("""INSERT INTO teachers(name, email, phone_number, gender, date_of_birth, address, qualification,
                            subject_specialization, salary) VALUES (?,?,?,?,?,?,?,?,?)""", (name,email,phoneno,gender,dob,address,
                                                                                            qualification,subject,salary))
    con.commit()
# Function For Updating A Teacher's Details:
def update_teachers_details():
        checkid = int(input("Enter Your ID: "))
        c.execute("SELECT * FROM teachers WHERE teacher_id = ?", (checkid,))
        idsuccess = c.fetchone()
        if idsuccess:
            menuin2 = int(input("""1. Update Phone No
2. Update Salary
3. Mark Resignation
> """))
            if menuin2 == 1:
              newphoneno = input("Enter New Phone Number: ")
              c.execute("UPDATE teachers SET phone_number = ? WHERE rowid = ?", (newphoneno, checkid))
              con.commit()
              print("Phone Number Updated Successfully")
              con.close()
            elif menuin2 == 2:
              newsalary = input("Enter New Salary: ")
              c.execute("UPDATE teachers SET salary = ? WHERE rowid = ?", (newsalary, checkid))
              con.commit()
              print("Salary Updated Successfully")
              con.close()
            elif menuin2 == 3: 
              markresignation = input("Mark Resignation (Yes/No): ")
              if markresignation.lower() == "yes":
                 resign = "Resigned"
                 c.execute("UPDATE teachers SET status = ? WHERE rowid = ?", (resign, checkid))
                 con.commit()
                 print("Status Marked Resignated Successfully")
                 con.close()
              elif markresignation.lower() == "no":
                  print("Status Is Active")
        else:
            print("I'd Not Found")
# Function for showing all teachers:
def show_all_teachers():
   c.execute("SELECT * FROM teachers")
   rows = c.fetchall()
   print(f"{'ID:':<3} {'Name:':<12} {'Email:':<21} {'Phone No:':<10} {'Gender:':<10}")
   print("-" * 60)
   for row in rows:
    print(f"{row[0]:<3} {row[1]:<12} {row[2]:<22} {row[3]:<9} {row[4]:<10}")
   print(f"\n{'DOB:':<16} {'Address:':<15} {'Qualifications:':<16} {'Subject:':<11} {'Salary:':<10}")
   print("-" * 70)
   for row in rows:
    print(f"{row[5]:<16} {row[6]:<17} {row[7]:<14} {row[8]:<11} {row[9]:<10}")
   print(f"\n{'Status:':<3}")
   print("-" * 8)
   for row in rows:
    print(f"{row[10]:<3}")
# Function for searching students:
def search_students():
        menuin2 = int(input("""1. By ID
2. By Name
3. By course id
> """))
        if menuin2 == 1:
            search_id = input("Enter Student ID: ")
            c.execute("SELECT * FROM STUDENTS WHERE id = ?", (search_id,))
            id_result = c.fetchall()
            if id_result:
                print(f"{'ID:':<3} {'Name:':<15} {'DOB:':<12} {'Gender:':<10} {'Course ID:':<10}")
                print("-" * 60)
                for row in id_result:
                    print(f"{row[0]:<3} {row[1]:<15} {row[2]:<13} {row[3]:<12} {row[7]:<10}")
                print(f"\n{'Address:':<20} {'Email:':<25} {'Phone:':<15} {'Fees Paid:':<11} {'Fees Due:':<10}")
                print("-" * 90)
                for row in id_result:
                    print(f"{row[4]:<20} {row[5]:<25} {row[6]:<16} {row[10]:<11} {row[11]:<10}")
            else:
                print("No student found with this ID")
        elif menuin2 == 2:
            search_name = input("Enter Student Name: ")
            c.execute("SELECT * FROM STUDENTS WHERE name = ?", (search_name,))
            name_result = c.fetchall()
            if name_result:
                print(f"{'ID:':<3} {'Name:':<15} {'DOB:':<12} {'Gender:':<10} {'Course ID:':<10}")
                print("-" * 60)
                for row in name_result:
                    print(f"{row[0]:<3} {row[1]:<15} {row[2]:<13} {row[3]:<12} {row[7]:<10}")
                print(f"\n{'Address:':<20} {'Email:':<25} {'Phone:':<15} {'Fees Paid:':<11} {'Fees Due:':<10}")
                print("-" * 90)
                for row in name_result:
                    print(f"{row[4]:<20} {row[5]:<25} {row[6]:<16} {row[10]:<11} {row[11]:<10}")
            else:
                print("No student found with this name")
        elif menuin2 == 3:
            search_course = input("Enter Student course id: ")
            c.execute("SELECT * FROM STUDENTS WHERE course_id = ?", (search_course,))
            course_result = c.fetchall()
            if course_result:
                print(f"{'ID:':<3} {'Name:':<15} {'DOB:':<12} {'Gender:':<10} {'Course ID:':<10}")
                print("-" * 60)
                for row in course_result:
                    print(f"{row[0]:<3} {row[1]:<15} {row[2]:<13} {row[3]:<12} {row[7]:<10}")
                print(f"\n{'Address:':<20} {'Email:':<25} {'Phone:':<15} {'Fees Paid:':<11} {'Fees Due:':<10}")
                print("-" * 90)
                for row in course_result:
                    print(f"{row[4]:<20} {row[5]:<25} {row[6]:<16} {row[10]:<11} {row[11]:<10}")
            else:
                print("No student found with this course id")
# Function for searching teachers:
def search_teachers():
    menuin2 = int(input("""1. By ID
2. By Name
3. By subject
> """))
    if menuin2 == 1:
            search_id = input("Enter teachers ID: ")
            c.execute("SELECT * FROM teachers WHERE id = ?", (search_id,))
            id_result = c.fetchall()
            if id_result:
                print(f"{'ID:':<3} {'Name:':<12} {'Email:':<21} {'Phone No:':<10} {'Gender:':<10}")
                print("-" * 60)
                for row in id_result:
                 print(f"{row[0]:<3} {row[1]:<12} {row[2]:<22} {row[3]:<9} {row[4]:<10}")
                print(f"\n{'DOB:':<16} {'Address:':<15} {'Qualifications:':<16} {'Subject:':<11} {'Salary:':<10}")
                print("-" * 70)
                for row in id_result:
                 print(f"{row[5]:<16} {row[6]:<17} {row[7]:<14} {row[8]:<11} {row[9]:<10}")
                print(f"\n{'Status:':<3}")
                print("-" * 8)
                for row in id_result:
                 print(f"{row[10]:<3}")
            else:
                print("No teacher found with this ID")
    elif menuin2 == 2:
            search_name = input("Enter teacher Name: ")
            c.execute("SELECT * FROM teachers WHERE name = ?", (search_name,))
            name_result = c.fetchall()
            if name_result:
                print(f"{'ID:':<3} {'Name:':<12} {'Email:':<21} {'Phone No:':<10} {'Gender:':<10}")
                print("-" * 60)
                for row in name_result:
                 print(f"{row[0]:<3} {row[1]:<12} {row[2]:<22} {row[3]:<9} {row[4]:<10}")
                print(f"\n{'DOB:':<16} {'Address:':<15} {'Qualifications:':<16} {'Subject:':<11} {'Salary:':<10}")
                print("-" * 70)
                for row in name_result:
                 print(f"{row[5]:<16} {row[6]:<17} {row[7]:<14} {row[8]:<11} {row[9]:<10}")
                print(f"\n{'Status:':<3}")
                print("-" * 8)
                for row in name_result:
                 print(f"{row[10]:<3}")
            else:
                print("No teacher found with this name")
    elif menuin2 == 3:
            search_subject = input("Enter teacher subject: ")
            c.execute("SELECT * FROM teachers WHERE subject_specialization = ?", (search_subject,))
            search_subject = c.fetchall()
            if search_subject:
                print(f"{'ID:':<3} {'Name:':<12} {'Email:':<21} {'Phone No:':<10} {'Gender:':<10}")
                print("-" * 60)
                for row in search_subject:
                 print(f"{row[0]:<3} {row[1]:<12} {row[2]:<22} {row[3]:<9} {row[4]:<10}")
                print(f"\n{'DOB:':<16} {'Address:':<15} {'Qualifications:':<16} {'Subject:':<11} {'Salary:':<10}")
                print("-" * 70)
                for row in search_subject:
                 print(f"{row[5]:<16} {row[6]:<17} {row[7]:<14} {row[8]:<11} {row[9]:<10}")
                print(f"\n{'Status:':<3}")
                print("-" * 8)
                for row in search_subject:
                 print(f"{row[10]:<3}")
            else:
                print("No student found with this course id")