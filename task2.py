import pandas as pd
import statistics 

studend_data = {

    "student_name" : ["ajay","hari","vijay","harish","venkent","dinesh","naveen"],
    "department" : ["B.tech","EEE","B.tech","b.sc","b.com","BCA","m.com"],
    "attendance" : [65,55,80,95,75,68,88],
    "marks" : [1800,2500,2458,1987,2584,2665,2547]

}

data = pd.DataFrame(studend_data)
print(data)

# find top 5 students

top_5 = data.sort_values(by="marks", ascending = False).head(3)
print(f"top 5 student :{top_5}")

# calculate average marks

# avg_marks = data["marks"].mean()
# print(avg_marks)

avg_marks = statistics.mean(data["marks"])
print(f"average marks :{avg_marks}")

# find highest & lowest marks

highest_mark = max(data["marks"])
print(f"highest mark :{highest_mark}")

lowest_mark = min(data["marks"])
print(f"lowest mark : {lowest_mark}")

# count student per department

counts = data["department"].value_counts()
print(f"count of student : {counts}")

# find student with attendance < 75%

low_attendance = data[data["attendance"] < 75]
print(low_attendance)




dp = [1,2,4,3,7,8,6,9]

dp.sort()
print(dp)








