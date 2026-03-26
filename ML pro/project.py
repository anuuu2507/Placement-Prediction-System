# import pandas as pd

# df = pd.read_csv("placement.csv")

# print(df.head())


# import pandas as pd

# df = pd.read_csv("placement.csv")

# # Remove useless columns
# df = df.drop(["Email", "Name"], axis=1)

# print(df.head())
# from sklearn.preprocessing import LabelEncoder

# le = LabelEncoder()

# for col in df.columns:
#     if df[col].dtype == 'object':
#         df[col] = le.fit_transform(df[col])

# print(df.head())



from pyexpat import model

import pandas as pd
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("placement.csv")

df = df.drop(["Email", "Name"], axis=1)

df = df.apply(LabelEncoder().fit_transform)

print(df.head())

# What you just did (very important)

# You:
# ✔ Loaded dataset
# ✔ Cleaned data
# ✔ Converted text → numbers

# 👉 This is called:
# 👉 Data Preprocessing (core ML step)


from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Step 1: Split data
X = df.drop("Placement(Y/N)?", axis=1)
y = df["Placement(Y/N)?"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Step 2: Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Step 3: Predict
y_pred = model.predict(X_test)

# Step 4: Accuracy
print("Accuracy:", accuracy_score(y_test, y_pred))

import pickle
pickle.dump(model, open("model.pkl", "wb"))