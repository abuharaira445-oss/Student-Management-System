import database
menu = int(input("""1. Student Operation
2. View Courses & Stats
3. Fees Submission
4. Attendance Management
5. Teacher Management
6. Search From Database
> """))
if menu == 1:
    menuin = int(input("""1. Add New Student
2. Update Student Details
3. Delete Student Records
4. View All Students
> """))
    if menuin == 1:
        database.add_new_student()
        print("Operation Successful. Your ID Is: ",database.c.lastrowid,",")
        print("Please Remember Your Row ID For Future Operations")
    elif menuin == 2:
        updateid = int(input("Enter Student ID: "))
        menuin2 = int(input("""1. Name
2. DOB
3. Gender
4. Address
5. Email
6. Phone
7. Course ID
8. Enrollment Date
9. Fees Paid
10. Fees Due
> """))
        if menuin2 == 1:
            namupdate = input("Enter New Name: ")
            database.c.execute("UPDATE STUDENTS SET name = ? WHERE rowid = ?", (namupdate, updateid))
            database.con.commit()
            print("Name Changed Successfully")
            database.con.close()
        elif menuin2 == 2:
            dobupdate = input("Enter New Date Of Birth: ")
            database.c.execute("UPDATE STUDENTS SET dob = ? WHERE rowid = ?", (dobupdate, updateid))
            database.con.commit()
            print("Date Of Birth Changed Successfully")
            database.con.close()
        elif menuin2 == 3:
            genderupdate = input("Enter New Gender: ")
            database.c.execute("UPDATE STUDENTS SET gender = ? WHERE rowid = ?", (genderupdate, updateid))
            database.con.commit()
            print("Gender Changed Successfully")
            database.con.close()
        elif menuin2 == 4:
            addressupdate = input("Enter New Address: ")
            database.c.execute("UPDATE STUDENTS SET address = ? WHERE rowid = ?", (addressupdate, updateid))
            database.con.commit()
            print("Address Changed Successfully")
            database.con.close()
        elif menuin2 == 5:
            emailupdate = input("Enter New Email: ")
            database.c.execute("UPDATE STUDENTS SET gender = ? WHERE rowid = ?", (emailupdate, updateid))
            database.con.commit()
            print("Email Changed Successfully")
            database.con.close()
        elif menuin2 == 6:
            phoneupdate = input("Enter New Phone No: ")
            database.c.execute("UPDATE STUDENTS SET phone = ? WHERE rowid = ?", (phoneupdate, updateid))
            database.con.commit()
            print("Phone Changed Successfully")
            database.con.close()
        elif menuin2 == 7:
            courseidupdate = input("Enter New Course ID: ")
            database.c.execute("UPDATE STUDENTS SET course_id = ? WHERE rowid = ?", (courseidupdate, updateid))
            database.con.commit()
            print("Course Changed Successfully")
            database.con.close()
        elif menuin2 == 8:
            enrollmentdateupdate = input("Enter New Enrollment Date: ")
            database.c.execute("UPDATE STUDENTS SET enrollment_date = ? WHERE rowid = ?", (enrollmentdateupdate, updateid))
            database.con.commit()
            print("Enrollment Date Changed Successfully")
            database.con.close()
        elif menuin2 == 9:
            feespaidupdate = input("Enter Fees Paid: ")
            database.c.execute("UPDATE STUDENTS SET fees_paid = ? WHERE rowid = ?", (feespaidupdate, updateid))
            database.con.commit()
            print("Fees Changed Successfully")
            database.con.close()
        elif menuin2 == 10:
            feesdueupdate = input("Enter Fees Due: ")
            database.c.execute("UPDATE STUDENTS SET fees_due = ? WHERE rowid = ?", (feesdueupdate, updateid))
            database.con.commit()
            print("Fees Changed Successfully")
            database.con.close()
    elif menuin == 3:
        database.delete_a_record()
        print("Operation Successful")
    elif menuin == 4:
        print("List Of All Students:")
        database.show_all_students()
elif menu == 2:
    database.show_course_stats()
    database.con.close()
elif menu == 3:
    database.fee_submission()
    database.con.close()
elif menu == 4:
    menuin = int(input("""1. Mark Attendance
2. View Attendance History
3. Check Attendance Percentage
> """))
    if menuin == 1:
        database.mark_attendance()
    elif menuin == 2:
        database.view_attendance_history()
    elif menuin == 3:
        rollno = int(input("Enter Student's Roll No: "))
        database.attendance_summary(rollno)
elif menu == 5:
    menuin = int(input("""1. Add New Teacher
2. Edit Teacher's Details
3. Remove Teacher
4. See All Teachers
> """))
    if menuin == 1:
        database.add_new_teacher()
        print("Teacher Added Successfully. Your ID Is: ",database.c.lastrowid)
    elif menuin == 2: 
        database.update_teachers_details()
    elif menuin == 3:
        deleteid = int(input("Enter Teacher I'd: "))
        database.c.execute("SELECT * FROM teachers WHERE teacher_id = ?", (deleteid,))
        idsuccess = database.c.fetchone()
        if idsuccess:
            confirmation = input("Are You Sure To Delete This Teacher's Record? Yes/No: ")
            if confirmation.lower() == "yes":
               database.c.execute("DELETE FROM teachers WHERE rowid = ?", (deleteid,))
               database.con.commit()
               print("Teacher's Record Deleted Successfully")
               database.con.close()
            elif confirmation.lower() == "no":
                print("Teacher's Record Isn't Deleted")
        else:
            print("Wrong Teacher I'd")
    elif menuin == 4:
        print("List Of All Teachers:")
        database.show_all_teachers()
elif menu == 6:
    menuin = int(input("""1. Students
2. Teachers
> """))
    if menuin == 1:
       database.search_students()
       database.con.close()
    elif menuin == 2:
        database.search_teachers()
        database.con.close()