
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/gap-analysis")
def gap_analysis():
    return jsonify({"gaps": [
        "No dual-approval for high-value transactions",
        "Sanctions list not integrated",
        "SWIFT message validation missing"
    ]})

if __name__ == "__main__":
    app.run(port=5004)
