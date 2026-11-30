import pandas as pd

data = pd.read_csv("subjects.csv")

print("Subject Details")
print(data.to_string())
