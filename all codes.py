# ==================== Program 1.1: Display values and their data types ====================
name = "Aarav"
age = 20
percentage = 86.5
is_student = True

print("Name:", name, type(name))
print("Age:", age, type(age))
print("Percentage:", percentage, type(percentage))
print("Student:", is_student, type(is_student))


# ==================== Program 1.2: Perform arithmetic operations ====================
a = 18
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)


# ==================== Program 1.3: Use comparison and logical operators ====================
x = 12
y = 8

print(x > y)
print(x == y)
print(x != y)
print((x > 10) and (y < 10))
print((x < 10) or (y < 10))
print(not (x == y))


# ==================== Program 1.4: Read input and perform type conversion ====================
length = float(input("Enter length: "))
width = float(input("Enter width: "))

area = length * width
perimeter = 2 * (length + width)

print(f"Area = {area:.2f}")
print(f"Perimeter = {perimeter:.2f}")


# ==================== Program 2.1: Display a message and perform a calculation in Jupyter ====================
print("Welcome to Data Wrangling and Data Visualization")
x = 25
y = 15
print("Sum =", x + y)


# ==================== Program 2.2: Import commonly used libraries ====================
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("NumPy:", np.__version__)
print("pandas:", pd.__version__)
print("Matplotlib:", plt.matplotlib.__version__)
print("Seaborn:", sns.__version__)


# ==================== Program 2.3: Create a simple Markdown and code workflow ====================
# In a Markdown cell, write:
# ### Student Performance Analysis
# This notebook demonstrates a simple calculation.

marks = [78, 85, 92, 67, 88]
print("Average marks:", sum(marks) / len(marks))


# ==================== Program 2.4: Create a quick plot from a library ====================
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
steps = [4200, 5100, 4800, 6500, 7200]

plt.plot(days, steps, marker="o")
plt.title("Daily Steps")
plt.xlabel("Day")
plt.ylabel("Number of Steps")
plt.grid(True)
plt.show()


# ==================== Program 3.1: List operations ====================
marks = [78, 85, 92, 67, 85]

print("Original:", marks)
marks.append(90)
marks.remove(67)
print("Updated:", marks)
print("First three:", marks[:3])
print("Maximum:", max(marks))
print("Sorted:", sorted(marks))


# ==================== Program 3.2: Tuple operations ====================
coordinates = (12, 25, 40)

print("Tuple:", coordinates)
print("First value:", coordinates[0])
print("Length:", len(coordinates))
print("Count of 25:", coordinates.count(25))
print("Index of 40:", coordinates.index(40))


# ==================== Program 3.3: Set operations ====================
class_a = {101, 102, 103, 104}
class_b = {103, 104, 105, 106}

print("Union:", class_a | class_b)
print("Intersection:", class_a & class_b)
print("Difference:", class_a - class_b)
print("Symmetric difference:", class_a ^ class_b)


# ==================== Program 3.4: Dictionary operations ====================
student = {
    "name": "Riya",
    "roll_no": 24,
    "marks": 88
}

print("Name:", student["name"])
student["grade"] = "A"
student["marks"] = 91

for key, value in student.items():
    print(key, ":", value)


# ==================== Program 4.1: Function to calculate factorial ====================
def factorial(n):
    result = 1
    for value in range(1, n + 1):
        result *= value
    return result

number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Factorial is not defined for negative integers.")
else:
    print("Factorial =", factorial(number))


# ==================== Program 4.2: Function to check even or odd ====================
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"

for number in [10, 13, 24, 31]:
    print(number, "is", check_even_odd(number))


# ==================== Program 4.3: Function with a default argument ====================
def calculate_bill(amount, tax_rate=0.05):
    return amount + amount * tax_rate

print("Default tax:", calculate_bill(1000))
print("Tax at 18%:", calculate_bill(1000, 0.18))


# ==================== Program 4.4: Use a lambda function with map() ====================
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda n: n ** 2, numbers))

print("Numbers:", numbers)
print("Squares:", squares)


# ==================== Program 5.1: Create NumPy arrays ====================
import numpy as np

a = np.array([10, 20, 30, 40])
b = np.array([[1, 2, 3], [4, 5, 6]])

print("1-D array:", a)
print("2-D array:\n", b)
print("Shape:", b.shape)
print("Dimensions:", b.ndim)
print("Data type:", b.dtype)


# ==================== Program 5.2: Generate arrays using NumPy functions ====================
import numpy as np

print("Zeros:\n", np.zeros((2, 3)))
print("Ones:\n", np.ones((2, 2)))
print("Range:", np.arange(1, 11, 2))
print("Evenly spaced:", np.linspace(0, 1, 5))
print("Identity:\n", np.eye(3))


# ==================== Program 5.3: Indexing, slicing and reshaping ====================
import numpy as np

a = np.arange(1, 13)
print("Original:", a)
print("Elements 3 to 7:", a[2:7])

matrix = a.reshape(3, 4)
print("Reshaped:\n", matrix)
print("Second row:", matrix[1, :])
print("Third column:", matrix[:, 2])


# ==================== Program 5.4: Array arithmetic and statistics ====================
import numpy as np

marks = np.array([72, 85, 91, 68, 84])
bonus = np.array([2, 1, 0, 5, 1])

print("Updated marks:", marks + bonus)
print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Standard deviation:", np.std(marks))
print("Minimum / Maximum:", np.min(marks), np.max(marks))


# ==================== Program 6.1: Create a Series and DataFrame ====================
import pandas as pd

marks = pd.Series([78, 85, 92, 67], name="Marks")
print(marks)

data = {
    "Name": ["Asha", "Ravi", "Meera", "Kabir"],
    "Department": ["CSE", "IT", "CSE", "IT"],
    "Marks": [78, 85, 92, 67]
}

df = pd.DataFrame(data)
print(df)


# ==================== Program 6.2: Inspect, select, filter and sort data ====================
import pandas as pd

df = pd.DataFrame({
    "Name": ["Asha", "Ravi", "Meera", "Kabir"],
    "Marks": [78, 85, 92, 67],
    "Attendance": [90, 82, 96, 75]
})

print(df.head())
print(df.info())
print(df.describe())
print(df.loc[df["Marks"] >= 80, ["Name", "Marks"]])
print(df.sort_values("Marks", ascending=False))


# ==================== Program 6.3: Handle missing values and duplicates ====================
import pandas as pd

df = pd.DataFrame({
    "Name": ["Asha", "Ravi", "Asha", "Meera"],
    "Marks": [78, None, 78, 92],
    "City": ["Jaipur", "Delhi", "Jaipur", None]
})

print("Missing values:\n", df.isnull().sum())

df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["City"] = df["City"].fillna("Unknown")

print("Cleaned data:\n", df)


# ==================== Program 6.4: Group and aggregate records ====================
import pandas as pd

df = pd.DataFrame({
    "Department": ["CSE", "IT", "CSE", "IT", "CSE"],
    "Marks": [78, 85, 92, 67, 88]
})

summary = df.groupby("Department")["Marks"].agg(
    ["count", "mean", "min", "max"]
)
print(summary)


# ==================== Program 7.1: Create a line plot ====================
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [120, 150, 135, 180, 210]

plt.plot(months, sales, marker="o", label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales (units)")
plt.legend()
plt.grid(True)
plt.show()


# ==================== Program 7.2: Create a bar chart ====================
import matplotlib.pyplot as plt

subjects = ["Python", "DBMS", "OS", "Networks"]
marks = [85, 78, 91, 82]

plt.bar(subjects, marks)
plt.title("Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.show()


# ==================== Program 7.3: Create a scatter plot ====================
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6]
marks = [45, 52, 61, 68, 78, 86]

plt.scatter(hours, marks)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()


# ==================== Program 7.4: Create a histogram and save the figure ====================
import matplotlib.pyplot as plt

scores = [45, 52, 55, 61, 64, 66, 68, 72, 75, 78, 80, 82, 85, 88, 90, 92, 95]

plt.hist(scores, bins=5, edgecolor="black")
plt.title("Distribution of Scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.savefig("score_histogram.png", dpi=300, bbox_inches="tight")
plt.show()


# ==================== Program 8.1: Create a histogram with a density curve ====================
import seaborn as sns
import matplotlib.pyplot as plt

scores = [45, 52, 55, 61, 64, 66, 68, 72, 75, 78, 80, 82, 85, 88, 90, 92, 95]

sns.histplot(scores, bins=6, kde=True)
plt.title("Score Distribution")
plt.xlabel("Score")
plt.show()


# ==================== Program 8.2: Create a box plot ====================
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Department": ["CSE"] * 5 + ["IT"] * 5,
    "Marks": [72, 78, 85, 90, 94, 65, 70, 76, 82, 88]
}

sns.boxplot(data=data, x="Department", y="Marks")
plt.title("Marks Distribution by Department")
plt.show()


# ==================== Program 8.3: Create a scatter plot with hue ====================
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
    "Hours": [1, 2, 3, 4, 5, 6],
    "Marks": [45, 52, 61, 68, 78, 86],
    "Group": ["A", "A", "B", "B", "A", "B"]
})

sns.scatterplot(data=df, x="Hours", y="Marks", hue="Group")
plt.title("Study Hours and Marks by Group")
plt.show()


# ==================== Program 8.4: Create a correlation heatmap ====================
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
    "Hours": [1, 2, 3, 4, 5, 6],
    "Assignments": [2, 3, 4, 5, 6, 7],
    "Marks": [45, 52, 61, 68, 78, 86]
})

correlation = df.corr(numeric_only=True)
sns.heatmap(correlation, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation Heatmap")
plt.show()


# ==================== Program 9.1: Pie chart for category proportions ====================
import matplotlib.pyplot as plt

labels = ["Python", "Java", "C++", "Other"]
values = [40, 25, 20, 15]

plt.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
plt.title("Programming Language Preference")
plt.axis("equal")
plt.show()


# ==================== Program 9.2: Box plot and violin plot comparison ====================
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
    "Class": ["A"] * 6 + ["B"] * 6,
    "Score": [55, 60, 65, 70, 75, 90, 50, 62, 68, 72, 80, 95]
})

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

sns.boxplot(data=df, x="Class", y="Score", ax=axes[0])
axes[0].set_title("Box Plot")

sns.violinplot(data=df, x="Class", y="Score", ax=axes[1])
axes[1].set_title("Violin Plot")

plt.tight_layout()
plt.show()


# ==================== Program 9.3: Pair plot for multivariate exploration ====================
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "StudyHours": [1, 2, 3, 4, 5, 6],
    "Attendance": [60, 65, 70, 75, 85, 90],
    "Marks": [45, 52, 61, 68, 78, 86]
})

sns.pairplot(df)
plt.show()


# ==================== Program 9.4: Mini visualization report ====================
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Department": ["CSE", "CSE", "IT", "IT", "ECE", "ECE"],
    "Student": ["A", "B", "C", "D", "E", "F"],
    "Marks": [88, 76, 91, 69, 82, 74],
    "Attendance": [92, 80, 95, 72, 86, 78]
})

print(df.describe(numeric_only=True))

sns.scatterplot(data=df, x="Attendance", y="Marks", hue="Department")
plt.title("Attendance vs Marks")
plt.show()

sns.barplot(data=df, x="Department", y="Marks", errorbar=None)
plt.title("Average Marks by Department")
plt.show()
```[cite: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
