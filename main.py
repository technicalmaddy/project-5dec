from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Employee Management API",
    description= "Employee CRUD Operation",
    version="1.0.0"
)

#employee data model
class Employee(BaseModel):
    name: str
    email: str
    deparment: str

#temporary employee storage
employees=[]

#Home API
@app.get("/")
def home():
    return{
        "message": "Welcome to Emoplyee Managment API",
        "status": "Success"
    }

#create empolyee
@app.post("/employees")
def create_empolyee(employee:Employee):

    new_employee = employee.model_dump()
    new_employee["id"] = len(employees) + 1

    employees.append(new_employee)

    return{
        "massage": "employee created successfully",
        "employee": new_employee
    }

#get all empolyee
@app.get("/employees/{employee_id}")
def get_employee(employee_id:int):

    for employee in employees:
        if employee["id"]== employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail= "employee not found"
    )

#update employee
@app.put("/employees/{employee_id}")
def update_employee(employee_id:int,employee:Employee):

    for index, existing in enumerate(employees):
        if existing["id"] == employee_id:

            updated = employee.model_dump()
            updated["id"] = "employee_id"

            employees[index] = updated

            return{
                "massage": "employee update successfully",
                "employee": updated
            }

    raise HTTPException(
        status_code=404,
        details="employee not found"
    ) 

#delete employee
@app.delete("/employees/{employee_id}")
def delete_employee(employee_id:int):

    for employee in employees:
      if employee["id"] == employee_id:

        employees.remove(employee)
        
        return{
            "massage":"employee deleted successfully"
        }
    raise HTTPException(
        status_code=404,
        detail="employee not fround"
    )
