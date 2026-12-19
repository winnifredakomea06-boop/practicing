def calculate_gpa() -> str | float : 
    """calculates the gpa of the students"""
    num_courses = (int(input("How many courses are you taking?")))

    courses=[]

    total_credits = 0.0
    total_points = 0.0

    for i in range(num_courses):
        course_name = input("What courses are you taking?")
        credit_hours = float(input("How many credit hours is the course?"))
        grade = input("What are your grades?")
        grade_points = grade_to_points(grade)
        course_points = quality_points(credit_hours, grade_points)
        total_credits = total_credits + credit_hours 
        total_points = total_points + course_points
        courses.append([course_name, credit_hours, grade, course_points])

    gpa = round((total_points)/(total_credits),3)
    
    for course in courses:
        print(f"{course[0]:<15}{course[1]:<10}{course[2]:<10}{course[3]:<15}") #heading on the courses

    print(f"Total credits:{total_credits}")
    print(f"Total Points:{total_points}")
    print(f"Final GPA:{gpa}") 
        
def quality_points(credit_hours: float, grade_to_points: float) -> float:
    """multiplies grade points by credit hours"""
    return round(grade_to_points * credit_hours,4)

   
def grade_to_points(grade: str) -> float: #work on accepting lower case grades
    """transforms the users grade into a number"""
    if grade == "A" or "a":
        return 4.0
    elif grade == "A-" or "a-":
        return 3.7
    elif grade == "B+" or "b+":
        return 3.3
    elif grade == "B" or "b":
        return 3.0
    elif grade == "B-" or "b-":
        return 2.7
    elif grade == "C+" or "c+":
        return 2.3
    elif grade == "C" or "c":
        return 2.0
    elif grade == "C-" or "c-":
        return 1.7
    elif grade == "D+" or "d+":
        return 1.3
    elif grade == "D" or "d":
        return 1.0
    elif grade == "D-" or "d-":
        return 0.7
    elif grade == "F" or "f":
        return 0.0

calculate_gpa()




