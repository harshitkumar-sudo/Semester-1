attempts=0
correct_password = "python123"

while attempts<3:
    entered = input("Enter Password: ")
    if entered==correct_password:
        print("Access Granted..!!")
        break
    attempts+=1
else:
    print("Account Locked..!!")