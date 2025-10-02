#  pylint: disable=missing-module-docstring
#  pylint: disable=missing-class-docstring
#  pylint: disable=missing-function-docstring
#  pylint: disable=invalid-name
#  pylint: disable=trailing-newlines
#  pylint: disable=trailing-whitespace
#  pylint: disable=missing-final-newline 

# HELP FROM developers.institute notes + videos + chat gpt
# MAINLY COPY PASTE but tried them again/ did some changers: -- NOPE STILL LOSTTTT.... 

# %%  <-- Marks a "cell" like Jupyter
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'C:\Users\stdx1\OneDrive\Developers.Institue\week10\hackaton\Medical Cost Personal Datasets\Medical Cost Personal Datasets\insurance.csv')
print(df.head)

sns.scatterplot(x="age", y="charges", hue="smoker", data=df)


