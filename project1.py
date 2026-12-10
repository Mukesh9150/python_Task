# STUDENT ACADEMIC PERFORMANCE ANALYSIS

students = {
    "Name" : ["akash","hari","venkant","ajay","aashiq","apsar","muja","ajith","prakash","harish"],
    "attendence" : [80,75,60,50,68,78,88,95,69,92],
    "marks" : [
    [88, 92, 85, 95, 90],
    [76, 80, 72, 84, 78],
    [42, 38, 45, 50, 40],
    [94, 96, 91, 98, 92],
    [55, 60, 58, 62, 54], 
    [82, 85, 80, 88, 84], 
    [35, 40, 32, 45, 38], 
    [90, 88, 86, 92, 89],
    [65, 68, 62, 70, 66],
    [78, 75, 80, 82, 79]
]
}

total_marks = []
for student_marks in students["marks"]:
    total_marks.append(sum(student_marks))

print("Total Marks List:", total_marks)
print("-" * 50)

print(f"{'Student Name':<12} | {'Attendance':<10} | {'Total':<6} | {'Average':<8} | {'Status'}")
print("-" * 55)


num_subjects = len(students["marks"][0])
pass_mark = 50

for i in range(len(students["Name"])):
    avg_marks = total_marks[i] / num_subjects
    
    if avg_marks >= pass_mark:
        status = "Pass"
    else:
        status = "Fail"
        
    print(f"{students['Name'][i]:<12} | {students['attendence'][i]:<9}% | {total_marks[i]:<6} | {avg_marks:<8.2f} | {status}")

