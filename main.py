from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.orm import Session

from .database import (
    Base,
    engine,
    get_db
)

from .schemas import (
    WarehouseCreate,
    WarehouseDetailResponse,
    PackageUpdate,
    PackageResponse
)

from . import service


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="Supply Chain Management API"
)



@app.post(
    "/warehouses",
    response_model=WarehouseDetailResponse,
    status_code=status.HTTP_201_CREATED
)
def create_warehouse(
    warehouse_data: WarehouseCreate,
    db: Session = Depends(get_db)
):

    return service.create_warehouse(
        db,
        warehouse_data
    )
@app.get(
    "/warehouses/{warehouse_id}",
    response_model=WarehouseDetailResponse,
    status_code=status.HTTP_200_OK
)
def get_warehouse_detail(
    warehouse_id: int,
    db: Session = Depends(get_db)
):

    warehouse = service.get_warehouse_detail(
        db,
        warehouse_id
    )

    if not warehouse:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Warehouse not found"
        )

    return warehouse

@app.patch(
    "/packages/{package_id}",
    response_model=PackageResponse,
    status_code=status.HTTP_200_OK
)
def update_package(
    package_id: int,
    package_data: PackageUpdate,
    db: Session = Depends(get_db)
):

    package = service.update_package(
        db,
        package_id,
        package_data
    )

    if not package:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Package not found"
        )

    return package



@app.delete(
    "/waybills/{waybill_id}",
    status_code=status.HTTP_200_OK
)
def delete_waybill(
    waybill_id: int,
    db: Session = Depends(get_db)
):

    result = service.delete_waybill(
        db,
        waybill_id
    )

    if not result:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Waybill not found"
        )

    return {
        "message": "Waybill deleted successfully"
    }