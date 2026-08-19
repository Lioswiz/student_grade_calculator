def student_grade_calculator():
    student_name = input("enter student name: ")
    score1 = int(input("enter first score: "))
    score2 = int(input("enter second score: "))

    total = score1 + score2
    average = total / 2
    if average >= 50:
        grade ="pass"
    else:
        grade="fail"
    print(student_name)
    print( total)
    print(average)
    print(grade)
student_grade_calculator()