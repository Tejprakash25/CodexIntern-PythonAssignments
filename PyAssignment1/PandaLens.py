import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

if not os.path.exists('plots'):
    os.makedirs('plots')

data = pd.read_csv('data.csv')

print("here is the data preview:")
print(data.head())

average_age = data["Age"].mean()
print(f"Average age: {average_age:.2f}")

plt.figure(figsize=(6,4))
data.groupby("Department")["Salary"].mean().plot(kind='bar')
plt.title("Average Salary by Department")
plt.ylabel("Salary")
plt.tight_layout()
plt.savefig("images/bar_chart.png")
plt.close()

plt.figure(figsize=(6,4))
plt.scatter(data["Age"], data["Salary"], c="blue", alpha=0.6)
plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.tight_layout()
plt.savefig("images/scatter_plot.png")
plt.close()

numeric_data = data.select_dtypes(include=['number'])

sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap of Numeric Data")
plt.savefig("images/heatmap.png")
plt.close()

print("\n Charts have been saved in the 'images' folder.")