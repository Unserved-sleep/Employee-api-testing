from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Employee
from app.schemas import EmployeeCreate
from app.auth import get_current_user

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.post("/")
def create_employee(
        employee: EmployeeCreate,
        db: Session = Depends(get_db),
        current_user: str = Depends(get_current_user)
):
    new_employee = Employee(
        name=employee.name,
        department=employee.department,
        designation=employee.designation
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


@router.get("/")
def get_employees(
        db: Session = Depends(get_db),
        current_user: str = Depends(get_current_user)
):
    return db.query(Employee).all()


@router.get("/{employee_id}")
def get_employee(
        employee_id: int,
        db: Session = Depends(get_db),
        current_user: str = Depends(get_current_user)
):
    employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee



@router.put("/{employee_id}")
def update_employee(
        employee_id: int,
        data: EmployeeCreate,
        db: Session = Depends(get_db),
        current_user: str = Depends(get_current_user)
):
    employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee.name = data.name
    employee.department = data.department
    employee.designation = data.designation

    db.commit()
    db.refresh(employee)

    return employee


@router.delete("/{employee_id}")
def delete_employee(
        employee_id: int,
        db: Session = Depends(get_db),
        current_user: str = Depends(get_current_user)
):
    employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(employee)
    db.commit()

    return {
        "message": "Employee deleted successfully"
    }