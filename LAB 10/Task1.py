import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
data = pd.read_csv("Salary_dataset.csv")

# Input feature and output
x = data["YearsExperience"].values
y = data["Salary"].values

print("Dataset:")
print(data.head())

# 2. Normalize the input and scale the output
x_mean = np.mean(x)
x_std = np.std(x)

x_scaled = (x - x_mean) / x_std
y_scaled = y / 1000

# 3. Initialize parameters
w = 0
b = 0

# 4. Compute Cost Function
def compute_cost(x, y, w, b):
    m = len(x)
    total_cost = 0

    for i in range(m):
        prediction = w * x[i] + b
        error = prediction - y[i]
        total_cost += error ** 2

    return total_cost / (2 * m)


# 5. Compute Gradient
def compute_gradient(x, y, w, b):
    m = len(x)

    dj_dw = 0
    dj_db = 0

    for i in range(m):
        prediction = w * x[i] + b
        error = prediction - y[i]

        dj_dw += error * x[i]
        dj_db  += error

    dj_dw = dj_dw / m
    dj_db = dj_db / m

    return dj_dw, dj_db


# 6. Gradient Descent
def gradient_descent(x, y, w, b, alpha, iterations):

    for i in range(iterations):

        dj_dw, dj_db = compute_gradient(x, y, w, b)

        w = w - alpha * dj_dw
        b = b - alpha * dj_db

    return w, b


# 7. Train the model
alpha = 0.05           # learning capacity
iterations = 10000

w, b = gradient_descent(
    x_scaled, y_scaled, w, b, alpha, iterations
)

# 8. Display final parameters and cost
cost = compute_cost(x_scaled, y_scaled, w, b)

print("\nTraining Complete!")
print("Weight (w):", w)
print("Bias (b):", b)
print("Final Cost:", cost)


# 9. Make predictions
predictions = w * x_scaled + b

# Convert predictions back into original salary units
predicted_salary = predictions * 1000

print("\nActual Salary vs Predicted Salary")

for i in range(len(x)):
    print(
        "Experience:", x[i],
        "Actual Salary:", y[i],
        "Predicted Salary:", round(predicted_salary[i], 2)
    )


# 10. Predict salary for new experience
years = float(input("\nEnter years of experience: "))

new_x = (years - x_mean) / x_std
salary = (w * new_x + b) * 1000

print("Predicted Salary:", round(salary, 2))


# 11. Plot dataset and regression line
plt.scatter(x, y, color="blue", label="Actual Data")

plt.plot(
    x,
    predicted_salary,
    color="red",
    label="Regression Line"
)

plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.title("Linear Regression: Experience vs Salary")

plt.legend()
plt.grid(True)
plt.show()