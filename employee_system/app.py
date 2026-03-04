from flask import Flask, request, jsonify, render_template
from database import create_table
import employee as emp

app = Flask(__name__)

# Create table when app starts
create_table()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(emp.list_employees())


@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.json
    result = emp.add_employee(
        data["name"],
        data["email"],
        data["department"],
        data["salary"]
    )
    return jsonify(result)


@app.route("/employees/<int:id>", methods=["PUT"])
def update_employee(id):
    data = request.json
    result = emp.update_employee(id, data["field"], data["value"])
    return jsonify(result)


@app.route("/employees/<int:id>", methods=["DELETE"])
def delete_employee(id):
    result = emp.delete_employee(id)
    return jsonify(result)


@app.route("/employees/avg-salary", methods=["GET"])
def avg_salary():
    return jsonify(emp.avg_salary_by_department())


if __name__ == "__main__":
    app.run(debug=True)