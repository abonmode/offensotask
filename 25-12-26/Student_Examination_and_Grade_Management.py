#Student Examination and Grade Management


student_count = int(input("Enter Number of Students: "))

if student_count <= 0:

    print("Invalid Student Count")

else:

    for i in range(1, student_count + 1):

        print("\nStudent", i)

        name = input("Enter Student Name: ")

        total_marks = 0
        subject_failed = False

        for j in range(1, 6):

            marks = int(input(f"Enter Subject {j} Marks: "))

            while marks < 0 or marks > 100:

                print("Invalid Marks! Enter Between 0 and 100")

                marks = int(input(f"Enter Subject {j} Marks Again: "))

            total_marks += marks

            if marks < 40:
                subject_failed = True

        percentage = total_marks / 5

        if subject_failed == False:

            if percentage >= 50:

                result = "Pass"

                if percentage >= 90:
                    grade = "A+"

                elif percentage >= 80:
                    grade = "A"

                elif percentage >= 70:
                    grade = "B"

                elif percentage >= 60:
                    grade = "C"

                else:
                    grade = "D"

            else:

                result = "Fail"
                grade = "F"

        else:

            result = "Fail"
            grade = "F"

        print("\n----- Student Result -----")

        print("Student Name:", name)
        print("Total Marks:", total_marks, "/ 500")
        print("Percentage:", percentage, "%")
        print("Result:", result)
        print("Grade:", grade)

        print("--------------------------")
