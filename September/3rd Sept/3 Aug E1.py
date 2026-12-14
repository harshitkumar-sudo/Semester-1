student_name="Meera"
semester_fee= 60000
scholarship_percentage=15

scholarship_amount = (scholarship_percentage/100)*semester_fee
net_fee = semester_fee - scholarship_amount

print("Student: ", student_name)
print("Scholarship: ", scholarship_percentage)
print("Scholarship amount: ", scholarship_amount)
print("Net fee: ", net_fee)