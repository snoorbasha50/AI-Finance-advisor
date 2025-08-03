def build_features(user_doc):
    # print("User document",user_doc)
    features = {}

    # Phone (for reference only)
    features["phone"] = user_doc.get("phone")

    # -----------------------------
    # 📊 Credit Report Features
    # -----------------------------
   # Extract creditReport data
    credit_reports = user_doc.get("creditReport", [])
    print("Credit reports",credit_reports)
    if credit_reports and isinstance(credit_reports, list):
     credit = credit_reports[0]  # take the latest or only report

     features["creditScore"] = int(credit.get("score", 0))

     summary = credit.get("summary", {})
     account_summary = summary.get("account", {})

     total_accounts = int(account_summary.get("creditAccountTotal", 0))
     active_accounts = int(account_summary.get("creditAccountActive", 0))

     features["hasLoan"] = 1 if total_accounts > 0 else 0
     features["numActiveAccounts"] = active_accounts

     # Optional: outstanding balance
     balances = summary.get("totalOutstandingBalance", {})
     features["totalOutstandingBalance"] = int(balances.get("outstandingBalanceAll", 0))

    else:
    
     features["creditScore"] = 0
     features["hasLoan"] = 0
     features["numActiveAccounts"] = 0
     features["totalOutstandingBalance"] = 0


    # # -----------------------------
    # # 💰 Net Worth Features
    # # -----------------------------
    # networth = user_doc.get("netWorth", {})
    # features["totalNetWorth"] = networth.get("totalNetWorthValue", {}).get("units", 0)

    # asset_values = networth.get("assetValues", [])
    # features["numAssets"] = len(asset_values)

    # liability_values = networth.get("liabilityValues", [])
    # features["numLiabilities"] = len(liability_values)

    # # -----------------------------
    # # 📈 Mutual Fund Features
    # # -----------------------------
    # mf_data = user_doc.get("mfTransactions", {})
    # mf_txns = mf_data.get("mutualFundTransactions", [])
    # features["numMfTxns"] = len(mf_txns)
    # features["hasMutualFunds"] = 1 if len(mf_txns) > 0 else 0

    # # -----------------------------
    # # 🏦 Bank Transaction Features
    # # -----------------------------
    # bank_data = user_doc.get("bankTransactions", {})
    # bank_txns = bank_data.get("transactions", [])
    # features["numBankTxns"] = len(bank_txns)

    # # -----------------------------
    # # 🏢 EPF Features
    # # -----------------------------
    # epf_data = user_doc.get("epfDetails", {})
    # features["hasEpf"] = 1 if epf_data else 0

    # # -----------------------------
    # # 📉 Stock Features
    # # -----------------------------
    # stock_data = user_doc.get("stockTransactions", {})
    # stock_txns = stock_data.get("transactions", [])
    # features["numStockTxns"] = len(stock_txns)
    # features["hasStocks"] = 1 if len(stock_txns) > 0 else 0
     
     print("features extracted",features)

     return features


def label_user(features):
    score = 0

    # ✅ Credit score thresholds
    credit_score = features.get("creditScore", 0)
    if credit_score > 750:
        score += 1
    if credit_score > 800:
        score += 1

    # ✅ Net worth thresholds
    # networth = features.get("totalNetWorth", 0)
    # if networth > 5_00_000:
    #     score += 1
    # elif networth > 2_00_000:
    #     score += 0.5

    # # ✅ Asset diversity
    # if features.get("hasMutualFunds") or features.get("hasStocks"):
    #     score += 0.5
    # if features.get("hasEpf"):
    #     score += 0.5

    # Final Label
    if score >= 2.5:
        return 2  # Good
    elif score >= 1.5:
        return 1  # Average
    else:
        return 0  # Poor





