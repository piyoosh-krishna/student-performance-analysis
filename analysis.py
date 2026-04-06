import pandas as pd
import matplotlib.pyplot as plt

print("Student Performance Analysis Project")

# Load dataset
df = pd.read_csv("student.csv")

# Show first rows
print("Dataset Preview:\n", df.head())

# Select marks
marks = df[["G1", "G2", "G3"]]

# Average marks
df["Average"] = marks.mean(axis=1)

# Top student
top = df.loc[df["Average"].idxmax()]
print("\nTop Student:\n", top)

# Subject averages
print("\nAverage Scores:\n", marks.mean())

# Graph
marks.head(10).plot(kind="bar")
plt.title("Student Marks Comparison (First 10 Students)")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()

#Pass/Fail Analysis
df["Result"] = df["G3"].apply(lambda x: "Pass" if x >= 10 else "Fail")
print("\nPass/Fail Count:\n", df["Result"].value_counts())

#Gender-wise Performance
print("\nAverage Marks by Gender:\n", df.groupby("sex")["G3"].mean())

#Gender Graph
df.groupby("sex")["G3"].mean().plot(kind="bar")
plt.title("Average Final Score by Gender")
plt.xlabel("Gender")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()

#Top 5 Students
top5 = df.sort_values(by="Average", ascending=False).head(5)
print("\nTop 5 Students:\n", top5[["G1","G2","G3","Average"]])