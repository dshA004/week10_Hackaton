#  pylint: disable=missing-module-docstring
#  pylint: disable=missing-class-docstring
#  pylint: disable=missing-function-docstring
#  pylint: disable=invalid-name
#  pylint: disable=trailing-newlines
#  pylint: disable=trailing-whitespace
#  pylint: disable=missing-final-newline


import pandas as pd

df = pd.read_csv(r'C:\Users\stdx1\OneDrive\Developers.Institue\week10\hackaton\Medical Cost Personal Datasets\Medical Cost Personal Datasets\insurance.csv')
print(df.head)



# print("Shape:", df.shape)

print(df.info()) 
# gives the 'name' of each column
# give expected data type of each column 
# Non-Null Count = Number of entries in the column that are not missing 


# Descriptive Statistics:
print(df.describe()) 
# print(df.columns)





# check for missing value
# print(df.isnull().sum()) # no missing value 


# NOTES:-- CHAT GPT -- not neccesary ?-
## oldest and youngest:
# Filter only smokers
# smokers = df[df['smoker'] == 'yes']

# Youngest smoker
# youngest_age = smokers['age'].min()

# Oldest smoker
# oldest_age = smokers['age'].max()

# print("Youngest smoker age:", youngest_age)
# print("Oldest smoker age:", oldest_age)



# TRIED: 
# to know how many peple smoke are not there are:
smokers = df['smoker'].value_counts()
print(smokers)
# # to know how many different region there are:
region = df['region'].value_counts()
print(region)


# print(df.describe(include='all'))
# print(df['smoker'].value_counts())
# print(df['region'].value_counts())



# CHECK EXPLORATORY FOLDER FOR 'GRAPH & all!'


# --------------------------------------------------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------------------------------------------------------

# DATA PREPROCESSING:
# check for duplicates
print(f"Duplicates:", df.duplicated().sum())
# Remove duplicates
df = df.drop_duplicates()


# check for outliers   ?????
# Plot boxplot for BMI
# %%  <-- Marks a "cell" like Jupyter
import seaborn as sns
import matplotlib.pyplot as plt

# sns.boxplot(x=df['bmi'])
# plt.title("Boxplot of BMI") 
# plt.show()


df.columns = df.columns.str.lower().str.strip()
df = df.rename(columns={'children': 'dependents'}) # change children to dependents ==> kids who depends on the person who is being charged
# df['sex'] = df['sex'].str.lower().str.strip()
# df['smoker'] = df['smoker'].str.lower().str.strip()
# df['region'] = df['region'].str.lower().str.strip()
# print("Duplicates after removal:", df.duplicated().sum())

print(df.info())
print(df.head())


# Normalize & Standardize

# Numeric columns: age, bmi, and charges
# print(df[['age', 'bmi', 'charges']].describe())



# COPY & PASTE ---- NOT TOO SURE WHAT'S HAPPENING -- 
# STANDARDIZATION:- scale the different numbers
# from sklearn.preprocessing import StandardScaler

# scaler = StandardScaler()
# df[["age", "bmi", "charges"]] = scaler.fit_transform(df[["age", "bmi", "charges"]])





# ENCODE categorical variables such as sex, smoker, and region to facilitate further analysis.
# COPIE KOLER: ---

# # # Encode categorical variables ===> convert them into 0s and 1s
# df_encoded = pd.get_dummies(df, columns=['sex', 'smoker', 'region'], drop_first=True)
# # Show the new column names
# print(df_encoded.columns)

# df_sorted = df.sort_values(by=['bmi', 'charges'], ascending=[False, False])
# print(df_sorted[['bmi', 'charges']].head())



df["sex"] = df["sex"].map({"female":0, "male":1})
df["smoker"] = df["smoker"].map({"no":0, "yes":1})

# Convert region into separate columns (one-hot encoding)
df = pd.get_dummies(df, columns=["region"], drop_first=True)

