import matplotlib.pyplot as plt
import seaborn as sns
data = [1,2,5,3,8,9,2,]
sns.histplot(data,bins = 9,kde =True)
plt.title("histgraph")
plt.show()