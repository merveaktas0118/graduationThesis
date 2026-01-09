from flask import Flask, render_template, request, redirect
from database import (
    init_db,
    add_customer,
    get_customers,
    add_record,
    get_records_by_customer,
    delete_record,
    delete_customer
)
from gold_api import get_gram_gold

app = Flask(__name__)
init_db()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        if name:
            add_customer(name)
            return redirect("/")

    customers = get_customers()
    return render_template("index.html", customers=customers)


@app.route("/customer/<int:customer_id>")
def customer_detail(customer_id):
    records = get_records_by_customer(customer_id)
    gram_price = get_gram_gold()

    total_borc = 0
    total_emanet = 0

    for r in records:
        gram = r[3]
        if r[1] == "Borç":
            total_borc += gram * gram_price
        else:
            total_emanet += gram * gram_price

    return render_template(
        "customer.html",
        records=records,
        customer_id=customer_id,
        total_borc=round(total_borc, 2),
        total_emanet=round(total_emanet, 2)
    )


@app.route("/record/add/<int:customer_id>", methods=["POST"])
def add_record_route(customer_id):
    add_record(
        customer_id,
        request.form["record_type"],
        request.form["gold_type"],
        float(request.form["gram"]),
        request.form["note"]
    )
    return redirect(f"/customer/{customer_id}")


@app.route("/record/delete/<int:record_id>/<int:customer_id>")
def delete_record_route(record_id, customer_id):
    delete_record(record_id)
    return redirect(f"/customer/{customer_id}")


@app.route("/customer/delete/<int:customer_id>")
def delete_customer_route(customer_id):
    delete_customer(customer_id)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
