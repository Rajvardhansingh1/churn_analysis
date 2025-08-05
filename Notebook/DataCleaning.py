import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score

df = pd.read_csv(r'Data\data_ecommerce_customer_churn.csv')

print(df.head())
df.columns = df.columns.str.strip().str.replace(' ', '_')
df.columns = [col.lower() for col in df.columns]

print(df.head())

print("missing Values :\n ", df.isnull().sum())

numeric_cols = df.select_dtypes(include=[np.number]).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())

print("missing Values :\n ", df.isnull().sum())
df['recency'] = df['daysincelastorder']
df['frequency'] = df['numberofdeviceregistered']
df['monetary'] = df['cashbackamount']

df['churn'] = df['churn'].apply(lambda x: 1 if x in [1, 'Yes', 'True', 'true'] else 0 )

final_df = df[[
    'tenure', 'warehousetohome', 'numberofdeviceregistered',
    'preferedordercat', 'satisfactionscore', 'maritalstatus',
    'numberofaddress', 'complain', 'daysincelastorder',
    'cashbackamount', 'churn'
]]


print(df.head())
print(df.columns.tolist())
print(final_df.head())
print(final_df.columns.tolist())




categorical_cols = final_df.select_dtypes(include=['object', 'category']).columns.tolist()
print(categorical_cols)
encoder = OneHotEncoder(sparse_output = False)
encoded_array = encoder.fit_transform(final_df[categorical_cols])
encoded_cols = encoder.get_feature_names_out(categorical_cols)
encoded_df = pd.DataFrame(encoded_array, columns= encoded_cols)
df_final = pd.concat([final_df.drop(columns=categorical_cols), encoded_df], axis=1)
print(df_final)
correlation = abs(df_final.corr()['churn']).sort_values(ascending=False)
# print(correlation)
y = df['churn']
x = df_final.drop(columns = ['churn'])
print(x)

x_train, x_test, y_train,y_test = train_test_split(x,y, test_size=0.2, stratify=y, shuffle=True)
model = RandomForestClassifier()
model.fit(x_train,y_train)

y_pred = model.predict(x_test)
print(classification_report(y_test, y_pred))
print('AUC Score:', roc_auc_score(y_test, model.predict_proba(x_test)[:,1]))
df_final['Churn_Prob'] = model.predict_proba(x)[:,1]
df_final.to_csv('Data/predicted_churn.csv', index=False)

final_df.to_csv(r'Data\data_cleaned.csv')


