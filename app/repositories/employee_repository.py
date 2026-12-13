from sqlalchemy import select

from app.database import SessionLocal
from app.models.employee import Employee


class EmployeeRepository:
    def get_all(self) -> list[Employee]:
        with SessionLocal() as session:
            return list(session.scalars(select(Employee).order_by(Employee.id)))

    def get_by_id(self, employee_id: int) -> Employee | None:
        with SessionLocal() as session:
            return session.get(Employee, employee_id)

    def create(self, name: str, email: str) -> Employee:
        with SessionLocal.begin() as session:
            employee = Employee(name=name, email=email)
            session.add(employee)
            session.flush()
            return employee

    def update(
        self, employee_id: int, name: str, email: str
    ) -> Employee | None:
        with SessionLocal.begin() as session:
            employee = session.get(Employee, employee_id)
            if employee is None:
                return None

            employee.name = name
            employee.email = email
            return employee

    def delete(self, employee_id: int) -> bool:
        with SessionLocal.begin() as session:
            employee = session.get(Employee, employee_id)
            if employee is None:
                return False

            session.delete(employee)
            return True