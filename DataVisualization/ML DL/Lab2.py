from pathlib import Path
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text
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

print(churn['churned'].value_counts())

# ex 8

yc = churn['churned']
Xc = churn.drop(columns=['customer_id', 'churned'])

Xc_train, Xc_test, yc_train, yc_test = train_test_split(Xc, yc, test_size=0.2, random_state=42, stratify=yc)

model2 = LogisticRegression(max_iter=1000)

model2.fit(Xc_train, yc_train)

print(model2.score(Xc_test[: 5], yc_test[: 5]))

print(model2.predict_proba(Xc_test[: 5]))

# ex 9

model3 = DecisionTreeClassifier(max_depth=3, random_state=42)

model3.fit(Xc_train, yc_train,)

print(model3.score(Xc_test, yc_test))


# 10

print(export_text(model3, feature_names=list(Xc.columns)))


# 11


print(churn.columns)

orders = churn[['orders_last_year', 'avg_order_value']]

scaler = StandardScaler()

orders_scaled = scaler.fit_transform(orders)

model4 = KMeans(n_clusters=3, n_init=10, random_state=42)
model4.fit(orders_scaled)

# print(model4.labels_)

churn['group'] = model4.labels_

print(churn['group'].value_counts())