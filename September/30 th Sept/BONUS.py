salary=int(input("Enter your salary: "))
if salary <= 25000:
    bonus = salary * 0.12
    print("Your bonus is:", bonus)
elif salary <= 50000:
    bonus = salary * 0.08
    print("Your bonus is:", bonus)
else:
    bonus = salary * 0.05
    print("Your bonus is:", bonus)

print("Total Salary after bonus is:", salary + bonus)