from fastapi import HTTPException, status

from app.models.employee import Employee
from app.schemas.employee_schema import EmployeeCreate, EmployeeUpdate
from app.services.employee_service import EmployeeService


class EmployeeController:
    def __init__(self, service: EmployeeService) -> None:
        self._service = service

    def get_all(self) -> list[Employee]:
        return self._service.get_all_employees()

    def get(self, employee_id: int) -> Employee:
        employee = self._service.get_employee(employee_id)
        if employee is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found",
            )
        return employee

    def create(self, employee: EmployeeCreate) -> Employee:
        return self._service.create_employee(employee.name, employee.email)

    def update(
        self, employee_id: int, employee: EmployeeUpdate
    ) -> Employee:
        updated_employee = self._service.update_employee(
            employee_id, employee.name, employee.email
        )
        if updated_employee is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found",
            )
        return updated_employee

    def delete(self, employee_id: int) -> None:
        if not self._service.delete_employee(employee_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found",
            )