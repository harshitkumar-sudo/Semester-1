age=int(input("Enter your age: "))
if age<0 or age>120:
    print("Invalid age. Please enter a value between 0 and 120.")
elif age in range(0, 5):
    print("Free")
elif age in range(5, 13):
    print("100Rs")
elif age in range(13, 60):
    print("200Rs")
else:
    print("120rs")