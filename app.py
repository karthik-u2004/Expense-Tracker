# -*- coding: utf-8 -*-
"""
Created on Mon Jun  8 15:27:29 2026

@author: karthik u
"""
from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

DATA_FILE = "data.json"


# ---------- DATA HANDLING ----------
def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


transactions = load_data()


# ---------- ROUTES ----------
@app.route("/")
def index():
    income = sum(t.get("amount", 0) for t in transactions if t.get("type") == "Income")
    expense = sum(t.get("amount", 0) for t in transactions if t.get("type") == "Expense")
    balance = income - expense

    return render_template(
        "index.html",
        transactions=transactions,
        balance=balance
    )


@app.route("/add", methods=["POST"])
def add():
    amount = request.form.get("amount")
    category = request.form.get("category")
    t_type = request.form.get("type")

    # Safety check
    if not amount or not category or not t_type:
        return redirect("/")

    try:
        amount = float(amount)
    except ValueError:
        return redirect("/")

    transactions.append({
        "amount": amount,
        "category": category,
        "type": t_type
    })

    save_data(transactions)
    return redirect("/")


@app.route("/delete/<int:index>")
def delete(index):
    if 0 <= index < len(transactions):
        transactions.pop(index)
        save_data(transactions)

    return redirect("/")


# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)