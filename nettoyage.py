import pandas as pd
from validate_mail import validate_email

df = pd.read_csv("customer_profiles.csv")
df.dropna()
df.drop(df[df['age'] < 0 | df['email'].str.contains(r'[^@]+@[^@]+\.[^@]+')].index)

df2 = pd.read_csv("viewing_data.csv")
df2.dropna()
df2["customer_id"].cumsum()

print (df2['customer_id'], df2['viewing_duration'])

