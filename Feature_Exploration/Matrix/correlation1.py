#  pylint: disable=missing-module-docstring
#  pylint: disable=missing-class-docstring
#  pylint: disable=missing-function-docstring
#  pylint: disable=invalid-name
#  pylint: disable=trailing-newlines
#  pylint: disable=trailing-whitespace
#  pylint: disable=missing-final-newline 

# HELP FROM developers.institute notes + videos + chat gpt
# ===> copy & paste --- need help

# %%  <-- Marks a "cell" like Jupyter
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'C:\Users\stdx1\OneDrive\Developers.Institue\week10\hackaton\Medical Cost Personal Datasets\Medical Cost Personal Datasets\insurance.csv')
print(df.head)


corr = df.corr(numeric_only=True)
plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()
