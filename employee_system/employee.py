import psycopg2.extras
from database import get_connection


def add_employee(name, email, department, salary):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO employees (name, email, department, salary) VALUES (%s, %s, %s, %s)",
            (name, email, department, salary)
        )
        conn.commit()
        return {"message": "Employee added successfully"}
    except Exception as e:
        return {"error": str(e)}
    finally:
        cursor.close()
        conn.close()


def update_employee(id, field, value):
    allowed_fields = ["name", "email", "department", "salary"]

    if field not in allowed_fields:
        return {"error": f"Field '{field}' is not allowed to update"}

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            f"UPDATE employees SET {field} = %s WHERE id = %s",
            (value, id)
        )
        conn.commit()
        return {"message": "Employee updated successfully"}
    except Exception as e:
        return {"error": str(e)}
    finally:
        cursor.close()
        conn.close()


def delete_employee(id):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM employees WHERE id = %s", (id,))
        conn.commit()
        return {"message": "Employee deleted successfully"}
    except Exception as e:
        return {"error": str(e)}
    finally:
        cursor.close()
        conn.close()


def list_employees():
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cursor.execute("SELECT * FROM employees ORDER BY id")
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    except Exception as e:
        return {"error": str(e)}
    finally:
        cursor.close()
        conn.close()


def avg_salary_by_department():
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cursor.execute("""
            SELECT department, ROUND(AVG(salary), 2) AS avg_salary
            FROM employees
            GROUP BY department
            ORDER BY department
        """)
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    except Exception as e:
        return {"error": str(e)}
    finally:
        cursor.close()
        conn.close()