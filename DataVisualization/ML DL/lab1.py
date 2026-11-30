from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn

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
