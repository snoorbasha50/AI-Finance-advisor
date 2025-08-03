import asyncio
import httpx
from store_data import store_user_data

async def fetch_mcp_data(phone: str) -> dict:
    base_url = "http://localhost:8080/mcp/stream"
    tools = [
        "fetch_bank_transactions",
        "fetch_credit_report",
        "fetch_epf_details",
        "fetch_mf_transactions",
        "fetch_stock_transactions",
        "fetch_net_worth"
    ]
    headers={
         "Content-Type": "application/json",
        "Mcp-Session-Id": "mcp-session-594e48ea-fea1-40ef-8c52-7552dd9272af"
    }

    result = {}
    async with httpx.AsyncClient() as client:
        for tool in tools:
            payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/call",
                "params": {
                    "name": tool,
                    "arguments": {}
                }
            }
            print("Payload sending",payload)
            resp = await client.post(f"{base_url}?phone={phone}", json=payload,headers=headers)
            result[tool] = resp.json().get("result", {})
            

    return result

# Wrapper to run sync store in async
def fetch_and_store(phone: str):
    data = asyncio.run(fetch_mcp_data(phone))
    store_user_data(phone, data)


phones = [
    "1111111111", "2222222222", "3333333333", "4444444444",
    "5555555555", "6666666666", "7777777777", "8888888888",
    "9999999999", "1010101010", "1212121212", "1414141414",
    "1313131313", "2020202020", "2121212121", "2525252525"
]


for phone in phones:
    print(f"📞 Processing {phone}...")
    fetch_and_store(phone)








