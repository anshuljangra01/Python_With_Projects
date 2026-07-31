# Common Seaborn Plots
# 1. Scatter Plot

# Shows the relationship between two numerical variables.

# import seaborn as sns

# tips = sns.load_dataset("tips")

# sns.scatterplot(x="total_bill", y="tip", data=tips)
# plt.show()vv'ff

# Use case: Finding correlations between variables.

# 2. Line Plot

# Shows trends over time or ordered data.

# sns.lineplot(x="size", y="tip", data=tips)
# plt.show()

# Use case: Time-series or trend analysis.

# 3. Bar Plot

# Displays the average value of a variable for each category.

# sns.barplot(x="day", y="total_bill", data=tips)
# plt.show()

# Use case: Comparing categories.

# 4. Histogram

# Shows the distribution of a numerical variable.

# sns.histplot(tips["total_bill"], bins=20)
# plt.show()

# Use case: Understanding data distribution.

# 5. Box Plot

# Shows the spread of data and detects outliers.

# sns.boxplot(x="day", y="total_bill", data=tips)
# plt.show()

# Use case: Comparing distributions across categories.

# 6. Violin Plot

# Similar to a box plot but also shows the density of the data.

# sns.violinplot(x="day", y="total_bill", data=tips)
# plt.show()
# 7. Count Plot

# Shows the frequency of each category.

# sns.countplot(x="day", data=tips)
# plt.show()
# 8. Heatmap

# Displays values in a matrix using colors.

# corr = tips.corr(numeric_only=True)

# sns.heatmap(corr, annot=True, cmap="coolwarm")
# plt.show()

# Use case: Visualizing correlation matrices.

# 9. Pair Plot

# Shows pairwise relationships among numerical variables.

# sns.pairplot(tips)
# plt.show()
# Customization Example
# sns.set_style("darkgrid")

# sns.scatterplot(
#     x="total_bill",
#     y="tip",
#     hue="sex",
#     size="size",
#     data=tips
# )

# plt.title("Tips vs Total Bill")
# plt.show()

# Here:

# hue colors points by category.
# size changes marker size based on a variable.
# title adds a chart title.
