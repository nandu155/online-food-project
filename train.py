import pandas as pd, pickle
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("dataset.csv")
df = df.drop(columns=[c for c in df.columns if "Unnamed" in c], errors="ignore")

for c in df.columns:
    if not pd.api.types.is_numeric_dtype(df[c]):
        df[c] = LabelEncoder().fit_transform(df[c].astype(str))

X = df.drop(columns=["Output", "Feedback"], errors="ignore")
y = df["Output"]

model = LogisticRegression(max_iter=1000)
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))
print("Done")
print(list(X.columns))
