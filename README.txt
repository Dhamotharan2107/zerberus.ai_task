Software Engineering Assignment - Zerberus.ai
=============================================

I have completed the Employee Management System, Queue using Two Stacks,
and the Bonus Task Scheduler (Option B - Topological Sort).


How to Run
----------

Task 1 - Queue using Two Stacks
--------------------------------
1. python two_stack.py


Task 2 - Employee Management System
-------------------------------------
1. pip install -r requirements.txt
2. cd employee_system
3. python app.py
4. Open http://127.0.0.1:5000


Bonus - Task Scheduler (Topological Sort)
------------------------------------------
1. python Topological.py


Project Structure
-----------------
TASK/
  two_stack.py          -> Task 1  : Queue using Two Stacks
  Topological.py        -> Bonus   : Task Scheduler using Topological Sort
  requirements.txt      -> Python dependencies
  employee_system/
    app.py              -> Flask API routes
    database.py         -> PostgreSQL database connection
    employee.py         -> Employee operations (add, update, delete, list, avg salary)
    templates/
      index.html        -> Frontend UI with API documentation tab


Tech Stack
----------
- Python
- Flask
- PostgreSQL (Aiven Cloud)
- HTML + CSS (Frontend)