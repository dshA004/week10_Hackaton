#  pylint: disable=missing-module-docstring
#  pylint: disable=missing-class-docstring
#  pylint: disable=missing-function-docstring
#  pylint: disable=invalid-name
#  pylint: disable=trailing-newlines
#  pylint: disable=trailing-whitespace
#  pylint: disable=missing-final-newline 

# HELP FROM developers.institute notes + videos + chat gpt(last code!)

# %%  <-- Marks a "cell" like Jupyter
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'C:\Users\stdx1\OneDrive\Developers.Institue\week10\hackaton\Medical Cost Personal Datasets\Medical Cost Personal Datasets\insurance.csv')
print(df.head)

# df = df.rename(columns={'children': 'dependents'})
# AGE:
plt.figure(figsize=(8, 5))
sns.histplot(df['age'], kde=True, bins=30, color = 'green', edgecolor = 'black', )
plt.title('Distribution of Age')
plt.xlabel('how many people')
plt.ylabel('Charges')
plt.show()


# BMI:
plt.figure(figsize=(8, 5))
sns.histplot(df['bmi'], kde=True, bins=30, color = 'pink', edgecolor = 'black', )
plt.title('Distribution of BMI')
plt.xlabel('bmi')
plt.ylabel('Charges')
plt.show()


# Dependent: children
plt.figure(figsize=(8, 5))
sns.histplot(df['children'], kde=True, bins=30, color = 'red', edgecolor = 'black', )
plt.title('Distribution of Dependent')
plt.xlabel('Dependent')
plt.ylabel('Charges')
plt.show()


plt.figure(figsize=(8, 5))
sns.histplot(df['charges'], kde=True, bins=30, color = 'orange', edgecolor = 'black', )
plt.title('Distribution of charges')
plt.xlabel('charges') 
plt.ylabel('number of people')
plt.show()



# Categorical counts
sns.countplot(x="smoker", data=df)
sns.countplot(x="region", data=df)
# %%
