from pymongo import MongoClient
from datetime import datetime
from parseData import parse_bank_transactions,parse_epf_details,parse_mf_transactions,parse_net_worth,parse_credit_report,parse_stock_transactions

client=MongoClient("mongodb://127.0.0.1:27017")
db = client["finance_ai"]
collection = db["user_financial_data"]



def store_user_data(phone: str, data: dict):
    print("Data coming to store",data)
    document = {
        "phone": phone,
        "fetchedAt": datetime.utcnow(),
        "bankTransactions": parse_bank_transactions(data) if "fetch_bank_transactions" in data else {},
        "creditReport": parse_credit_report(data) if "fetch_credit_report" in data else {},
        "epfDetails": parse_epf_details(data) if "fetch_epf_details" in data else {},
        "mfTransactions": parse_mf_transactions(data) if "fetch_mf_transactions" in data else {},
        "stockTransactions": parse_stock_transactions(data) if "fetch_stock_transactions" in data else {},
        "netWorth": parse_net_worth(data) if "fetch_net_worth" in data else {},
        "raw": data
    }

    collection.insert_one(document)