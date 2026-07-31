# matplot lib
# import matplotlib as plt
import matplotlib.pyplot as plt

x_coordinates = [1, 2, 3, 4]
y_coordinates = [10, 250, 30, 40]

plt.plot(x_coordinates, y_coordinates)
plt.show()


# plt.bar() chart create a bar graph 
products = ['Laptop', 'Tablet', 'Phone']
sales = [40, 25, 60]

plt.bar(products, sales)
plt.show()


# plt.scatter()  draw a scatter plot
study_hours = [1, 2, 3, 5, 6, 8]
scores = [55, 62, 65, 80, 85, 98]

plt.scatter(study_hours, scores)
plt.show()


# plt.hist()  Create a histogram 
ages = [19, 20, 20, 21, 22, 22, 22, 25, 29, 30]

plt.hist(ages, bins=4)
plt.show()


# plt.pie() Create a pie chart 
expenses = [500, 300, 200]
categories = ['Rent', 'Food', 'Utilities']

plt.pie(expenses, labels=categories, autopct='%1.1f%%')
plt.show()



# plt.title()  add a title in your chart at top 
plt.plot([1, 2, 3], [10, 20, 30])
plt.title("Company Growth over 3 Years")
plt.show()


# plt.xlabel() - label the x-axis 

plt.plot([1, 2, 3], [5, 10, 15])
plt.xlabel("Time (in Hours)")
plt.show()


# plt.ylabel() - label the y-axis

plt.plot([1, 2, 3], [5, 10, 15])
plt.ylabel("Temperature (Celsius)")
plt.show()


# # plt.legend() - Display  a legend

plt.plot([1, 2, 3], [10, 20, 30], label="Store A")
plt.plot([1, 2, 3], [15, 15, 35], label="Store B")
plt.legend()
plt.show()



# plt.grid() - Show grid lines

plt.plot([1, 2, 3], [10, 50, 100])
plt.grid(True)
plt.show()

# plt.show()  display the plot 
import matplotlib.pyplot as plt

plt.plot([1, 2], [3, 4])
plt.show()





