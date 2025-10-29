
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///customers.db'
db = SQLAlchemy(app)

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80))
    dob = db.Column(db.Date)
    passport_no = db.Column(db.String(20))
    country = db.Column(db.String(50))
    risk_level = db.Column(db.String(10))

@app.route("/customers", methods=["POST"])
def add_customer():
    data = request.get_json()
    risk_level = "HIGH" if data['country'].upper() in ["IRAN", "NORTH KOREA"] else "LOW"
    new_customer = Customer(
        name=data['name'],
        dob=datetime.strptime(data['dob'], "%Y-%m-%d"),
        passport_no=data['passport_no'],
        country=data['country'],
        risk_level=risk_level
    )
    db.session.add(new_customer)
    db.session.commit()
    return jsonify({"id": new_customer.id, "risk_level": risk_level}), 201

@app.route("/customers", methods=["GET"])
def list_customers():
    customers = Customer.query.all()
    return jsonify([{
        "id": c.id,
        "name": c.name,
        "dob": c.dob.strftime("%Y-%m-%d"),
        "passport_no": c.passport_no,
        "country": c.country,
        "risk_level": c.risk_level
    } for c in customers])

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(port=5001)
