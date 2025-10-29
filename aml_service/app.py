
from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/aml/check")
def aml_check():
    try:
        txns = requests.get("http://localhost:5002/transactions").json()
    except:
        return jsonify([])
    flagged = [t for t in txns if t['amount'] > 10000 or t['protocol'] == 'SWIFT']
    return jsonify(flagged)

if __name__ == "__main__":
    app.run(port=5003)
