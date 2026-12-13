from app.models.employee import Employee
from app.repositories.employee_repository import EmployeeRepository


class EmployeeService:
    def __init__(self, repository: EmployeeRepository) -> None:
        self._repository = repository

    def get_all_employees(self) -> list[Employee]:
        return self._repository.get_all()

    def get_employee(self, employee_id: int) -> Employee | None:
        return self._repository.get_by_id(employee_id)

    def create_employee(self, name: str, email: str) -> Employee:
        return self._repository.create(name, email)

    def update_employee(
        self, employee_id: int, name: str, email: str
    ) -> Employee | None:
        return self._repository.update(employee_id, name, email)

    def delete_employee(self, employee_id: int) -> bool:
        return self._repository.delete(employee_id)