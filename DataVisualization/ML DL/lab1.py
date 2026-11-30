from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
import seaborn as sns
from sklearn.linear_model import LinearRegression


DATA = Path(__file__).parent # the folder this .py file is in
df = pd.read_csv(DATA / "apartments.csv")
apartments = pd.read_csv(DATA / "apartments.csv")
churn = pd.read_csv(DATA / "churn.csv")


print(sklearn.__version__)

print(pd.__version__)


# Ex 2
print(df.head())

print("shape:", df.shape)

# Ex 3

print(df['price_kr'].describe())

# ex 4

print(df.groupby('district')['price_kr'].agg(['mean']).sort_values('mean', ascending=False))

# ex 5

# Regression predicting a value price_kr, Label (y) = price_kr 
# I choose columns: area_m2, rooms and district

# Ex 6
# a. supervised, regression
# b. supervised, classificaiton
# c. unsupervised, clustering
# d. supervised, regression
# e. supervised, classification
# f. unsupervised

# 7.

fig, ax = plt.subplots(figsize=(9, 5))

sns.scatterplot(data=apartments, x='area_m2', y='price_kr', ax=ax)

# ax.set_ylim(0, 12000)

ax.set_title('Scatter plot of area vs price')
ax.set_xlabel('area (m2)')
ax.set_ylabel('price (kr)')

plt.show()

# 8.

model = LinearRegression() # 1. choose a model
X = df[['area_m2']]
y = df[['price_kr']]
model.fit(X, y) # 2. learn from examples

print(model.coef_)
print(model.intercept_)
# Slope k and crossing y-axis at m. y = k*x + m

# 9 
# X_new = [[70]]

# price = model.predict(X_new)
# print(price)

X_new = [[30], [70], [120]]
prices = model.predict(X_new)
print(prices)


# 11. Challange

X = df[['area_m2', 'distance_center_km']]
y = df['price_kr']
model.fit(X, y)

X_new = [[70, 1]]

print(model.predict(X_new))

# TODO Kolla vfr fel ??? ? ? ?? error ???? 