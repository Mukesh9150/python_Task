employees = [
    [101, "Arun", "IT", 65000, 92, 88],
    [102, "Priya", "HR", 55000, 85, 91],
    [103, "Rahul", "Finance", 70000, 76, 72],
    [104, "Karthik", "IT", 75000, 68, 48],
    [105, "Sneha", "HR", 60000, 95, 94],
    [106, "Vijay", "Finance", 72000, 82, 79],
    [107, "Divya", "IT", 68000, 88, 85],
    [108, "Suresh", "Finance", 58000, 71, 55],
    [109, "Meena", "HR", 62000, 89, 87],
    [110, "Ajay", "IT", 58000, 74, 63]
]

def print_emp(emp):
    print(f"id: {emp[0]} | name: {emp[1]:<8} | dep: {emp[2]:<8} | salary: rs:- {emp[3]:,}, attendance:{emp[4]}%, performance: {emp[5]}")

print(" EMPLOYEE PERFORMANCE ANALYSIS SYSTEM")


# 1. display employee details

print("\n--- 1. Employee details ---")
for emp in employees:
    print_emp(emp)

# 2. count employees

print("\n--- 2. count employee ---")  

total_employees = len(employees)  
print(f"total number of employees: {total_employees}")

# 3. average salary

print("\n--- 3. average salary ---")

avg_salary = sum(emp[3] for emp in employees) / total_employees
print(f"average salary: rs:- {avg_salary:,.2f}")


# 4. average performance

print("\n--- 4. average performance ---")

avg_perf = sum(emp[5] for emp in employees) / total_employees
print(f"average performance: {avg_perf:.2f}")


# 5. highest salary 

print("\n--- 5.highest salary ---")

hig_salary = max(employees, key = lambda x: x[3])
print_emp(hig_salary)


# 6. lowest salary

print("\n--- 6.lowest salary ---")

low_salary = min(employees, key = lambda x: x[3])
print_emp(low_salary)


# 7. top 3 performers

print("\n--- 7.top 3 performers ---")

top_perf = sorted(employees, key=lambda x: x[5], reverse=True) [:3]
for emp in top_perf:
     print(f" name: {emp[1]:<8} | performance: {emp[5]}")


# 8. Low attendance

print("\n--- 8.Low attendance ---")

for emp in employees:
    if emp[4] < 75:
        print(f"name: {emp[1]:<8} | department: {emp[2]:<8} | attendance: {emp[4]}%")

# 9. high performance

print("\n--- 9.high performance ---")    

high_perf = list(filter(lambda x: x[5] >= 80, employees))  
for emp in high_perf: 
    print_emp(emp) 

# 10. IT employees

print("\n--- 10.IT employees ---")  

it_emp = list(filter(lambda x: x[2] == "IT", employees))
for emp in it_emp:
    print_emp(emp)

    
