import matplotlib.pyplot as plt

# x = [1, 2, 3, 4, 5]
# y = [10, 20, 25, 30, 40]
# plt.plot(x, y)
# plt.title("Line Plot Example")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()

# subjects = ["Math", "Science", "English"]
# marks = [85, 90, 78]
# plt.bar(subjects, marks, color='steelblue')
# plt.title("Marks by Subject")
# plt.show()

# height = [150, 160, 170, 180]
# weight = [50, 60, 68, 75]
# plt.scatter(height, weight)
# plt.title("Height vs Weight")
# plt.show()

# scores = [55, 60, 65, 70, 70, 75, 80, 85, 90, 95]
# plt.hist(scores, bins=5, color='orange', edgecolor='black')
# plt.title("Score Distribution")
# plt.show()

labels = ["Chrome", "Firefox", "Edge", "Others"]
shares = [65, 15, 12, 8]
plt.pie(shares, labels=labels, autopct="%1.1f%%")
plt.title("Browser Market Share")
plt.show()