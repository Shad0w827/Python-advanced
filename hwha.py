import numpy as np
import pandas as pd


names1 = ["Alice","Bob","Charlie","David","Emma","Frank","Grace","Hannah","Ian","Jack"]
values1 = [45,67,80,39,92,55,72,88,60,34]


names2 = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday","Holiday","Festival","Special"]
values2 = [22,18,25,30,15,28,35,40,12,26]


print("CSV1 Array:", array1)
print("CSV2 Array:", array2)

print("CSV1 Mean:", np.mean(array1))
print("CSV1 Median:", np.median(array1))
print("CSV1 Sum:", np.sum(array1))

print("CSV2 Mean:", np.mean(array2))
print("CSV2 Median:", np.median(array2))
print("CSV2 Sum:", np.sum(array2))

filter1 = array1[array1 > 50]
filter2 = array2[array2 > 50]




d
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'Month': ['Jan', 'Feb', 'Mar', 'Apr'],
    'Sales': [300, 400, 350, 500]
})

plt.plot(df['Month'], df['Sales'], marker='o', label='Sales')
plt.title("Monthly Sales Line Chart")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.show()

plt.bar(df['Month'], df['Sales'], label='Sales')
plt.title("Monthly Sales Bar Chart")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.show()

plt.scatter(df['Month'], df['Sales'], label='Sales')
plt.title("Monthly Sales Scatter Plot")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.show()