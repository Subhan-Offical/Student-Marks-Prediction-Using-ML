import pandas as pd
from sklearn.linear_model import LinearRegression
data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9],
    "Scores": [30, 35, 40, 45, 50, 60, 65, 70, 80]
}
df = pd.DataFrame(data)
X = df[["Hours"]]
y = df["Scores"]
model = LinearRegression()
model.fit(X, y)
hours = float(input("Enter study hours: "))
predicted_score = model.predict([[hours]])
print(f"Predicted Score: {predicted_score[0]:.2f}")
