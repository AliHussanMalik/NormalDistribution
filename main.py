# from sklearn import datasets

# iris = datasets.load_iris()
import seaborn as sns
import matplotlib.pyplot as plt

iris = sns.load_dataset("iris")
sns.pairplot(iris, hue='species', palette='muted', height=2.0)
plt.show()

# print(iris)