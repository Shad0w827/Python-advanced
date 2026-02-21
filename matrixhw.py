# import numpy as np

# matrix1 = np.array([[1, 2, 3],
#                     [4, 5, 6],
#                     [7, 8, 9]])

# matrix2 = np.array([[9, 8, 7],
#                     [6, 5, 4],
#                     [3, 2, 1]])
# result = matrix1 + matrix2

# mean_value = np.mean(result)
# max_value = np.max(result)
# min_value = np.min(result)

# print("Results!")
# print(result)
# print("Mean:", mean_value)
# print("Maximum:", max_value)
# print("Minimum:", min_value)



import pandas as pd



data = pd.read_csv("../CSV_Files/students.csv")

students_above_60 = data[data["Marks"]>60]


average_marks = data.groupby("Subject")["Marks"].mean()


print("\nStudents scoring more than 60 marks:")
print(students_above_60)

print("\nAverage marks by subject:")
print(average_marks)
