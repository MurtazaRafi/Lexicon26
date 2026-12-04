from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
DATA = Path(__file__).parent
digits = load_digits() # built into scikit-learn, no file needed
churn = pd.read_csv(DATA / "churn.csv")


# # data = image with 64 pixels, target = what the answers is (a number 0-9 ) 
# print(digits.data.shape)   

# print(digits.target[:10])

# plt.imshow(digits.images[0], cmap="Greys")
# plt.show()

# Flatten 8x8 --> 64 features per row

# ex 2
X = digits.data
y = digits.target


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

model = LogisticRegression(max_iter=5000)
model.fit(X_train, y_train)

print(model.score(X_test, y_test))

# ex 3 

print(X[0])

X_scaled = X / 16

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42, stratify=y)

print(X_scaled)
model2 = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000, random_state=42)

model2.fit(X_train, y_train)

print(model2.score(X_test, y_test))

# ex 4