import matplotlib.pyplot as plt

sizes = [50,40,30,20,10]
labels = ['A','B','C','D','E']
plt.pie(sizes, labels = labels , autopct ='%1.1f%%')
plt.title("pie chart")
plt.show()