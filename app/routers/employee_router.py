from fastapi import APIRouter, Response, status

from app.controllers.employee_controller import EmployeeController
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.employee_schema import (
    EmployeeCreate,
    EmployeeResponse,
    EmployeeUpdate,
)
from app.services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["employees"])
controller = EmployeeController(EmployeeService(EmployeeRepository()))


@router.post(
    "",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_employee(employee: EmployeeCreate) -> EmployeeResponse:
    return controller.create(employee)


@router.get("", response_model=list[EmployeeResponse])
def get_employees() -> list[EmployeeResponse]:
    return controller.get_all()


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int) -> EmployeeResponse:
    return controller.get(employee_id)


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int, employee: EmployeeUpdate
) -> EmployeeResponse:
    return controller.update(employee_id, employee)


@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def delete_employee(employee_id: int) -> Response:
    controller.delete(employee_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)