
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///transactions.db'
db = SQLAlchemy(app)

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer)
    receiver_id = db.Column(db.Integer)
    amount = db.Column(db.Float)
    currency = db.Column(db.String(10))
    protocol = db.Column(db.String(10))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

@app.route("/transactions", methods=["POST"])
def add_transaction():
    data = request.get_json()
    txn = Transaction(**data)
    db.session.add(txn)
    db.session.commit()
    return jsonify({"id": txn.id}), 201

@app.route("/transactions", methods=["GET"])
def list_transactions():
    txns = Transaction.query.all()
    return jsonify([{
        "id": t.id,
        "sender_id": t.sender_id,
        "receiver_id": t.receiver_id,
        "amount": t.amount,
        "currency": t.currency,
        "protocol": t.protocol,
        "timestamp": t.timestamp.isoformat()
    } for t in txns])

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(port=5002)
