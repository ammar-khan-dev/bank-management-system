import json, os, random
from datetime import datetime
from flask import Flask, jsonify, render_template, request
from werkzeug.security import check_password_hash, generate_password_hash
app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ACC_FILE = os.path.join(BASE_DIR, "accounts.json")
TX_FILE = os.path.join(BASE_DIR, "transactions.json")
def load(path, default):
    if not os.path.exists(path):
        save(path, default)
        return default
    with open(path) as f:
        return json.load(f)
def save(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
def find_account(accounts, number):
    return next((a for a in accounts if a["account_number"] == str(number)), None)
def new_account_number(accounts):
    used = {a["account_number"] for a in accounts}
    while True:
        num = str(random.randint(100000, 999999))
        if num not in used:
            return num
def log_tx(number, tx_type, amount):
    data = load(TX_FILE, {"transactions": []})
    data["transactions"].append({"account_number": str(number), "type": tx_type, "amount": amount,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})
    save(TX_FILE, data)
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/api/signup", methods=["POST"])
def signup():
    p = request.get_json(force=True, silent=True) or {}
    name, password = (p.get("name") or "").strip(), p.get("password") or ""
    if not name or not password:
        return jsonify({"error": "Name aur password zaroori hain."}), 400
    deposit = max(float(p.get("initial_deposit") or 0), 0)
    data = load(ACC_FILE, {"accounts": []})
    number = new_account_number(data["accounts"])
    data["accounts"].append({"account_number": number, "name": name,
        "password_hash": generate_password_hash(password), "balance": deposit})
    save(ACC_FILE, data)
    if deposit: log_tx(number, "deposit", deposit)
    return jsonify({"message": "Account created.", "account_number": number, "name": name, "balance": deposit}), 201
@app.route("/api/login", methods=["POST"])
def login():
    p = request.get_json(force=True, silent=True) or {}
    acc = find_account(load(ACC_FILE, {"accounts": []})["accounts"], p.get("account_number"))
    if not acc or not check_password_hash(acc["password_hash"], p.get("password") or ""):
        return jsonify({"error": "Ghalat account number ya password."}), 401
    return jsonify({"message": "Login successful.", "account_number": acc["account_number"],
        "name": acc["name"], "balance": acc["balance"]}), 200
def move_balance(sign):
    p = request.get_json(force=True, silent=True) or {}
    number = str(p.get("account_number") or "").strip()
    try: amount = float(p.get("amount"))
    except (TypeError, ValueError): return jsonify({"error": "Amount valid number honi chahiye."}), 400
    if amount <= 0: return jsonify({"error": "Amount 0 se zyada honi chahiye."}), 400
    data = load(ACC_FILE, {"accounts": []})
    acc = find_account(data["accounts"], number)
    if not acc: return jsonify({"error": "Account nahi mila."}), 404
    if sign < 0 and amount > acc["balance"]: return jsonify({"error": "Balance kam hai."}), 400
    acc["balance"] += sign * amount
    save(ACC_FILE, data)
    log_tx(number, "deposit" if sign > 0 else "withdraw", amount)
    return jsonify({"message": "Success.", "balance": acc["balance"]}), 200
@app.route("/api/deposit", methods=["POST"])
def deposit(): return move_balance(1)
@app.route("/api/withdraw", methods=["POST"])
def withdraw(): return move_balance(-1)
@app.route("/api/balance", methods=["GET"])
def balance():
    number = str(request.args.get("account_number") or "").strip()
    acc = find_account(load(ACC_FILE, {"accounts": []})["accounts"], number)
    if not acc: return jsonify({"error": "Account nahi mila."}), 404
    return jsonify({"account_number": number, "balance": acc["balance"]}), 200
@app.route("/api/transactions", methods=["GET"])
def transactions():
    number = str(request.args.get("account_number") or "").strip()
    txs = [t for t in load(TX_FILE, {"transactions": []})["transactions"] if t["account_number"] == number]
    return jsonify({"transactions": txs}), 200
if __name__ == "__main__":
    app.run(debug=True, port=5000)