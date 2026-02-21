#data visualization
#-> Representing the data in graphical form

#library used = Matplotlib

# import matplotlib.pyplot as plt
# x = [1,2,3,4,]
# y = [10,20,25,30]
# plt.plot(x,y)
# plt.title("Line plot example")
# plt.xlabel("X axis")
# plt.ylabel("Y axis")
# plt.show()

#Types of charts
#1.Line plot
#-> Visualizing trends over time
#-> plt.plot(x,y)

#2. Bar chart
#-> Comparing the categories
#-> plt.bar(categories,values)

#3. Scatter plot
#-> showing relationships between two variables
#-> plt.scatter(x,y)

#4. Pie chart
#-> Showing proportional values as a whole
#-> plt.pie(values,labels=categories)

#bar chart example

# import matplotlib.pyplot as plt
# months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
# rainfall = [3.2,3.4,2.4,2.7,4.3,2.3,4.4,2.3,3.3,5.4,2.6,2.9]
# plt.bar(months,rainfall,color = "blue")
# plt.title("Rainfall over months")
# plt.xlabel("Months")
# plt.ylabel("Rainfall in inches")
# plt.show()

import matplotlib.pyplot as plt
names = ["Math","Science","English","Art"]
sizes = [25,30,20,25]
raang = ['gold','blue','red','green']
plt.pie(sizes,labels=names,colors = raang,autopct = '%1.1f%%', starttangle = 90)
plt.title('Pie chart example')
plt.axis('equal')
plt.show()