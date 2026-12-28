
import pandas as pd

# Create student records
data = {
    "Name": ["Sneha", "Rahul", "Priya", "Amit", "Sneha", None],
    "Marks": [85, 72, 95, None, 85, 60],
    "Age": [22, 23, 21, 22, 22, 24],
    "City": ["Pune", "Mumbai", "Pune", "Delhi", "Pune", None]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Original Student Data:")
print(df)

# Display DataFrame information
print("\nDataFrame Information:")
df.info()

# Calculate average marks
print("\nAverage Marks:")
print(df["Marks"].mean())

# Filter students with marks above 80
print("\nStudents with Marks Above 80:")
print(df[df["Marks"] > 80])

# Sort students by marks
print("\nStudents Sorted by Marks:")
print(df.sort_values(by="Marks", ascending=False))

# Handle missing values
df["Name"] = df["Name"].fillna("Unknown")
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["City"] = df["City"].fillna("Not Provided")

print("\nAfter Handling Missing Values:")
print(df)

# Remove duplicate records
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# Select specific columns
print("\nStudent Names and Marks:")
print(df[["Name", "Marks"]])

# Select rows using iloc
print("\nFirst Three Students:")
print(df.iloc[0:3])

# Filter students from Pune
print("\nStudents from Pune:")
print(df[df["City"] == "Pune"])

# Count students by city
print("\nStudents Count by City:")
print(df["City"].value_counts())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Save cleaned dataset
df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned student data saved successfully!")
print("\nPandas Practice Completed Successfully!")

# Save cleaned dataset
df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned student data saved successfully!")