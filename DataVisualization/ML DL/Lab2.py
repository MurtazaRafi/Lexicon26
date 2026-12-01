from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / "apartments.csv")
churn = pd.read_csv(DATA / "churn.csv")


# ex 1

district = pd.get_dummies(apartments['district'], dtype=int)

print(district)

y = apartments['price_kr']

X = apartments.drop(columns='price_kr')

X = pd.get_dummies(X, columns=["district"], dtype=int) # Turn to 1 and 0 so one can calculate on text values

print(X.columns)

# ex 2

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(len(y_train))
print(len(y_test))

# ex 3
model = LinearRegression()

model.fit(X_train, y_train)

print(model.score(X_test, y_test))

# ex 4
print(pd.Series(model.coef_, index=X.columns))

# ex 5 

print(apartments.head(1))

apartment = pd.DataFrame({'area_m2': [65], 'rooms': [3], 'floor': [2], 'year_built': [1995], 'distance_center_km': [1.8], 'balcony': [1], 'monthly_fee_kr': [3500], 'district_Centrum': [0], 'district_Eriksberg': [0], 
                          'district_Gottsunda': [0], 'district_Luthagen': [1], 'district_Sävja': [0]})

price = model.predict(apartment)

print(price)

# ex 6

