import pandas as pd

def PerformanceChecker():
    try:
        student = int(input("How many students? "))
    except:
        print("Invalid Number of Students")
        return  
        
    students = []

    for i in range(student):
        print(f"\nStudent {i+1}:")
        name = input("Student Name? ")
        math = int(input("Student's Math Score? "))
        eng = int(input("Student's English Score? "))
        science = int(input("Student's Science Score? "))
        average = round((math + eng + science) / 3, 2)
        
        scores = [math, eng, science]

        if 70 <= average <= 100:
            Grade = 'A'
        elif 60 <= average <= 69:
            Grade = 'B'
        elif 50 <= average <= 59:
            Grade = 'C'
        elif 40 <= average <= 49:
            Grade = 'D'
        else: 
            Grade = 'F'

        students.append({
            "Name": name,
            "Scores of Math, Eng and Sciences": scores,
            "Average": average,
            "Grade": Grade
        })

    print("\nAll Student Details:")
    for s in students:
        print(f"Name: {s['Name']}")
        print(f"Scores (Math, Eng, Science): {s['Scores of Math, Eng and Sciences']}")
        print(f"Average: {s['Average']}")
        print(f"Grade: {s['Grade']}\n")

    # ✅ Corrected here
    data = pd.DataFrame(students)
    data.to_csv("PerformanceChecker.csv", index=False, mode = 'a')
    print("✅ Saved Successfully!")

PerformanceChecker()
