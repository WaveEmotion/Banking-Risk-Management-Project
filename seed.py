
import requests

CUSTOMER_API = "http://localhost:5001/customers"
TRANSACTION_API = "http://localhost:5002/transactions"

customers = [
    {"name": "Alice Johnson", "dob": "1990-05-10", "passport_no": "X1234567", "country": "USA"},
    {"name": "Mohammad Reza", "dob": "1985-11-21", "passport_no": "IR889921", "country": "Iran"},
    {"name": "Chen Wei", "dob": "1992-04-03", "passport_no": "CH778899", "country": "China"},
    {"name": "John Doe", "dob": "1979-07-19", "passport_no": "P4567890", "country": "UK"},
]

customer_ids = []
for c in customers:
    resp = requests.post(CUSTOMER_API, json=c)
    if resp.status_code == 201:
        cid = resp.json()["id"]
        print(f"Created customer {c['name']} (ID: {cid})")
        customer_ids.append(cid)

transactions = [
    {"sender_id": customer_ids[0], "receiver_id": customer_ids[1], "amount": 15000.0, "currency": "USD", "protocol": "SWIFT"},
    {"sender_id": customer_ids[2], "receiver_id": customer_ids[0], "amount": 2500.0, "currency": "CNY", "protocol": "FIX"},
    {"sender_id": customer_ids[3], "receiver_id": customer_ids[2], "amount": 500.0, "currency": "GBP", "protocol": "FIX"},
    {"sender_id": customer_ids[1], "receiver_id": customer_ids[3], "amount": 22000.0, "currency": "USD", "protocol": "SWIFT"},
]

for txn in transactions:
    resp = requests.post(TRANSACTION_API, json=txn)
    if resp.status_code == 201:
        print(f"Created transaction from {txn['sender_id']} to {txn['receiver_id']}")
