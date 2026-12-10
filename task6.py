# n= 4
# for i in range(1,n+1):
#     print("*"*n)


# question 1

stud_marks = (85, 90, 78, 95, 88)

print("first marks:",stud_marks[0])
print("Third marks:",stud_marks[2])
print("Last marks:",stud_marks[-1])
print("second to the fourth position:",stud_marks[1:4])
print("Student marks:",sum(stud_marks))


# question 2

Student_Details = {
    "Student_name" : "harish", 
    "student_ID" : "abc1234", 
    "age" : 24,
    "department" : "b.tech",
    "marks" : 650
}

print(Student_Details)

print(Student_Details["Student_name"])
# print(Student_Details["student_ID"]["department"])

Student_Details.update({
    "marks": 600
})

print(Student_Details)

