import json

def parse_bank_transactions(data: dict) -> list:
    """
    Extracts and structures bank transactions from fetch_bank_transactions content.
    """
    bank_data = data.get("fetch_bank_transactions", {})
    content_items = bank_data.get("content", [])
    bank_transactions = []

    for item in content_items:
        if item.get("type") == "text":
            try:
                parsed = json.loads(item["text"])
                for bank_entry in parsed.get("bankTransactions", []):
                    structured_txns = []
                    for txn in bank_entry.get("txns", []):
                        # Convert list to structured dict
                        if isinstance(txn, list) and len(txn) >= 6:
                            structured_txns.append({
                                "amount": txn[0],
                                "description": txn[1],
                                "date": txn[2],
                                "txnType": txn[3],
                                "category": txn[4],
                                "closingBalance": txn[5]
                            })
                        else:
                            print("⚠️ Skipping malformed txn:", txn)

                    bank_transactions.append({
                        "bank": bank_entry.get("bank"),
                        "transactions": structured_txns
                    })
                break  # parsed successfully
            except json.JSONDecodeError as e:
                print("❌ Failed to parse bank text:", e)
                continue

    return bank_transactions




def parse_epf_details(data: dict) -> dict:
    """
    Extracts and structures EPF details from fetch_epf_details content.
    """
    epf_data = data.get("fetch_epf_details", {})
    content_items = epf_data.get("content", [])

    for item in content_items:
        if item.get("type") == "text":
            try:
                parsed = json.loads(item["text"])
                uan_accounts = parsed.get("uanAccounts", [])

                if not uan_accounts:
                    return {}

                raw_details = uan_accounts[0].get("rawDetails", {})
                
                est_details_clean = []
                for est in raw_details.get("est_details", []):
                    est_details_clean.append({
                        "employerName": est.get("est_name"),
                        "memberId": est.get("member_id"),
                        "office": est.get("office"),
                        "dojEPF": est.get("doj_epf"),
                        "doeEPF": est.get("doe_epf"),
                        "doeEPS": est.get("doe_eps"),
                        "netBalance": est.get("pf_balance", {}).get("net_balance"),
                        "employeeShare": est.get("pf_balance", {}).get("employee_share", {}),
                        "employerShare": est.get("pf_balance", {}).get("employer_share", {})
                    })

                overall_balance = raw_details.get("overall_pf_balance", {})

                return {
                    "establishments": est_details_clean,
                    "overallBalance": {
                        "pensionBalance": overall_balance.get("pension_balance"),
                        "currentPfBalance": overall_balance.get("current_pf_balance"),
                        "employeeShareTotal": overall_balance.get("employee_share_total", {}),
                        "employerShareTotal": overall_balance.get("employer_share_total", {})
                    }
                }

            except json.JSONDecodeError as e:
                print("❌ Failed to parse EPF text:", e)
                return {}

    return {}



def parse_mf_transactions(data: dict) -> list:
    # Extract the text content (JSON string)
    raw_json = data.get("fetch_mf_transactions", {}).get("content", [])[0].get("text", "")
    try:
        mf_data = json.loads(raw_json)  # Now it's a proper dict
    except json.JSONDecodeError:
        return []

    mf_transactions = mf_data.get("mfTransactions", [])
    cleaned = []

    for fund in mf_transactions:
        fund_name = fund.get("schemeName")
        folio = fund.get("folioId")
        isin = fund.get("isin")
        txns = fund.get("txns", [])

        for txn in txns:
            # txn structure: [orderType, date, nav, units, amount]
            if len(txn) >= 5:
                cleaned.append({
                    "schemeName": fund_name,
                    "folioId": folio,
                    "isin": isin,
                    "transactionType": "BUY" if txn[0] == 1 else "SELL",
                    "date": txn[1],
                    "nav": txn[2],
                    "units": txn[3],
                    "amount": txn[4]
                })

    return cleaned


def parse_net_worth(data):
    net_worth_data = data.get("fetch_net_worth", {})
    content_items = net_worth_data.get("content", [])

    for item in content_items:
        if item.get("type") == "text":
            try:
                parsed = json.loads(item["text"])
                return parsed  # return the parsed dictionary directly
            except json.JSONDecodeError as e:
                print("❌ Failed to parse net worth text:", e)
                continue

    return {} 



def parse_credit_report(tool_data):
    try:
        raw_text = tool_data.get("fetch_credit_report", {}).get("content", [])[0].get("text")
        if not raw_text:
            return None

        credit_data = json.loads(raw_text)
        credit_reports = credit_data.get("creditReports", [])

        parsed_reports = []

        for report in credit_reports:
            data = report.get("creditReportData", {})

            summary = data.get("creditAccount", {}).get("creditAccountSummary", {})
            score = data.get("score", {}).get("bureauScore", None)

            accounts = data.get("creditAccount", {}).get("creditAccountDetails", [])
            parsed_accounts = []
            for account in accounts:
                parsed_accounts.append({
                    "subscriberName": account.get("subscriberName"),
                    "accountType": account.get("accountType"),
                    "openDate": account.get("openDate"),
                    "currentBalance": account.get("currentBalance"),
                    "amountPastDue": account.get("amountPastDue"),
                    "paymentRating": account.get("paymentRating"),
                    "accountStatus": account.get("accountStatus"),
                })

            parsed_report = {
                "reportDate": data.get("creditProfileHeader", {}).get("reportDate"),
                "dob": data.get("currentApplication", {}).get("currentApplicationDetails", {}).get("currentApplicantDetails", {}).get("dateOfBirthApplicant"),
                "score": score,
                "summary": summary,
                "accounts": parsed_accounts
            }

            parsed_reports.append(parsed_report)

        return parsed_reports
    
    except Exception as e:
        print("Error parsing credit report:", e)
        return None




def parse_stock_transactions(tool_data):
    try:
        raw_text = tool_data.get("fetch_stock_transactions", {}).get("content", [])[0].get("text")
        if not raw_text:
            return None

        parsed_json = json.loads(raw_text)
        stock_txns = parsed_json.get("stockTransactions", [])
        
        transaction_type_map = {
            1: "BUY",
            2: "SELL",
            3: "BONUS",
            4: "SPLIT"
        }

        parsed_result = []

        for stock in stock_txns:
            isin = stock.get("isin")
            txns = stock.get("txns", [])

            for txn in txns:
                # Each txn can be [type, date, qty] or [type, date, qty, nav]
                txn_type_id = txn[0]
                txn_type = transaction_type_map.get(txn_type_id, "UNKNOWN")
                date = txn[1]
                quantity = txn[2]
                nav = txn[3] if len(txn) > 3 else None

                parsed_result.append({
                    "isin": isin,
                    "transactionType": txn_type,
                    "date": date,
                    "quantity": quantity,
                    "nav": nav
                })

        return parsed_result

    except Exception as e:
        print("Error parsing stock transactions:", e)
        return None
