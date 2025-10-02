#  pylint: disable=missing-module-docstring
#  pylint: disable=missing-class-docstring
#  pylint: disable=missing-function-docstring
#  pylint: disable=invalid-name
#  pylint: disable=trailing-newlines
#  pylint: disable=trailing-whitespace
#  pylint: disable=missing-final-newline 

# HELP FROM developers.institute notes + videos + chat gpt
# ===> copy & paste don't really get it 

# %%  <-- Marks a "cell" like Jupyter
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'C:\Users\stdx1\OneDrive\Developers.Institue\week10\hackaton\Medical Cost Personal Datasets\Medical Cost Personal Datasets\insurance.csv')
print(df.head)


plt.figure(figsize=(8,5))
sns.boxplot(x="children", y="charges", data=df)
plt.title("Medical Charges by Number of Children")
plt.show()
