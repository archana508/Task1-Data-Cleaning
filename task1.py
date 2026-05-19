import pandas as pd

# Load dataset
df = pd.read_csv("titanic.csv")

# Show first 5 rows
print("FIRST 5 ROWS")
print(df.head())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Fill missing Age values with average
df['Age'].fillna(df['Age'].mean(), inplace=True)

# Fill missing Embarked values with mode
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)

# Remove Cabin column because too many missing values
df.drop(columns=['Cabin'], inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Rename columns
df.rename(columns={
    'Sex': 'Gender',
    'Pclass': 'Passenger_Class'
}, inplace=True)

# Check data types
print("\nDATA TYPES")
print(df.dtypes)

# Save cleaned dataset
df.to_csv("cleaned_titanic.csv", index=False)

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")