from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
import pandas as pd

df = pd.read_csv(r'Data\data_cleaned.csv')
print(df.columns.tolist())
categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
print(categorical_cols)
encoder = OneHotEncoder(sparse_output = False)
encoded_array = encoder.fit_transform(df[categorical_cols])
encoded_cols = encoder.get_feature_names_out(categorical_cols)
encoded_df = pd.DataFrame(encoded_array, columns= encoded_cols)
df_final = pd.concat([df.drop(columns=categorical_cols), encoded_df], axis=1)
print(df_final)
correlation = abs(df_final.corr()['churn']).sort_values(ascending=False)
# print(correlation)
y = df['churn']
x = df_final.drop(columns = ['churn'])


# df_final = df_final.drop(columns = ['Unnamed: 0'], inplace= True)
# print(df_final)