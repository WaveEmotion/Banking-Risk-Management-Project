
from flask import Flask, render_template
import requests

app = Flask(__name__)

def safe_get_json(url):
    try:
        resp = requests.get(url)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"Failed to fetch {url}: {e}")
        return []

@app.route("/")
def dashboard():
    customers = safe_get_json("http://localhost:5001/customers")
    transactions = safe_get_json("http://localhost:5002/transactions")
    aml_alerts = safe_get_json("http://localhost:5003/aml/check")
    gaps = safe_get_json("http://localhost:5004/gap-analysis")
    return render_template("dashboard.html", customers=customers, transactions=transactions, aml=aml_alerts, gaps=gaps.get("gaps", []))

if __name__ == "__main__":
    app.run(port=5000)
