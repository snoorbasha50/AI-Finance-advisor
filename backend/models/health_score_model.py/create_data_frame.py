from pymongo import MongoClient
import pandas as pd
from feature_engineering import build_features,label_user
# Mongo connection
client = MongoClient("mongodb://127.0.0.1:27017")  # adjust if needed
db = client["finance_ai"]
collection = db["user_financial_data"]

# Feature + label building
all_rows = []
for user_doc in collection.find():
    try:
        features = build_features(user_doc)
        print("features extracted",features)
        label = label_user(features)
        print("Label extracted",label)
        features["label"] = label
        all_rows.append(features)
    except Exception as e:
        print(f"Skipping user {user_doc.get('phone')} due to error: {e}")

# Final DataFrame
df = pd.DataFrame(all_rows)

print(df.head())
