from sqlalchemy.orm import Session

from .models import (
    Warehouse,
    Package,
    Waybill
)


def create_warehouse(
    db: Session,
    warehouse_data
):

    try:

        new_warehouse = Warehouse(
            **warehouse_data.model_dump()
        )

        db.add(new_warehouse)

        db.commit()

        db.refresh(new_warehouse)

        return new_warehouse

    except Exception as e:

        db.rollback()

        raise e


def get_warehouse_detail(
    db: Session,
    warehouse_id: int
):

    warehouse = db.query(
        Warehouse
    ).filter(
        Warehouse.id == warehouse_id
    ).first()

    return warehouse



def update_package(
    db: Session,
    package_id: int,
    package_data
):

    package = db.query(
        Package
    ).filter(
        Package.id == package_id
    ).first()

    if not package:

        return None

    try:

        update_data = package_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():

            setattr(
                package,
                key,
                value
            )

        db.commit()

        db.refresh(package)

        return package

    except Exception as e:

        db.rollback()

        raise e

def delete_waybill(
    db: Session,
    waybill_id: int
):

    waybill = db.query(
        Waybill
    ).filter(
        Waybill.id == waybill_id
    ).first()

    if not waybill:

        return None

    try:

        db.delete(waybill)

        db.commit()

        return True

    except Exception as e:

        db.rollback()

        raise e