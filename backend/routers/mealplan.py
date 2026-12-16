import logging
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy import inspect as sa_inspect
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy.orm import joinedload
from pydantic_classes import *
from sql_alchemy import *
from database import get_db, integrity_error_detail
from bal_stdlib import *

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/mealplan/", response_model=None, tags=["MealPlan"])
def get_all_mealplan(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(MealPlan)
        mealplan_list = query.all()

        # Serialize with relationships included
        result = []
        for db_mealplan in mealplan_list:
            item_dict = db_mealplan.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)

            # Add many-to-many and one-to-many relationship objects (full details)
            related_plannedmeal_list = database.query(PlannedMeal).filter(PlannedMeal.mealPlan_id == db_mealplan.id).all()
            item_dict['plannedMeals'] = []
            for related_plannedmeal_obj in related_plannedmeal_list:
                related_plannedmeal_dict = related_plannedmeal_obj.__dict__.copy()
                related_plannedmeal_dict.pop('_sa_instance_state', None)
                item_dict['plannedMeals'].append(related_plannedmeal_dict)

            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(MealPlan).all()


@router.get("/mealplan/count/", response_model=None, tags=["MealPlan"])
def get_count_mealplan(database: Session = Depends(get_db)) -> dict:
    """Get the total count of MealPlan entities"""
    count = database.query(MealPlan).count()
    return {"count": count}


@router.get("/mealplan/paginated/", response_model=None, tags=["MealPlan"])
def get_paginated_mealplan(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of MealPlan entities"""
    total = database.query(MealPlan).count()
    mealplan_list = database.query(MealPlan).offset(skip).limit(limit).all()
    # By default, return flat entities (for charts/widgets)
    # Use detailed=true to get entities with relationships
    if not detailed:
        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "data": mealplan_list
        }

    result = []
    for db_mealplan in mealplan_list:
        plannedMeals_ids = database.query(PlannedMeal.id).filter(PlannedMeal.mealPlan_id == db_mealplan.id).all()
        item_data = {
            "mealplan": db_mealplan,
            "plannedMeals_ids": [x[0] for x in plannedMeals_ids]        }
        result.append(item_data)
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": result
    }


@router.get("/mealplan/{mealplan_id}/", response_model=None, tags=["MealPlan"])
async def get_mealplan(mealplan_id: int, database: Session = Depends(get_db)) -> MealPlan:
    db_mealplan = database.query(MealPlan).filter(MealPlan.id == mealplan_id).first()
    if db_mealplan is None:
        raise HTTPException(status_code=404, detail="MealPlan not found")

    plannedMeals_ids = database.query(PlannedMeal.id).filter(PlannedMeal.mealPlan_id == db_mealplan.id).all()
    response_data = {
        "mealplan": db_mealplan,
        "plannedMeals_ids": [x[0] for x in plannedMeals_ids]}
    return response_data



@router.post("/mealplan/", response_model=None, tags=["MealPlan"])
async def create_mealplan(mealplan_data: MealPlanCreate, database: Session = Depends(get_db)) -> MealPlan:


    db_mealplan = MealPlan(
        weekStartDate=mealplan_data.weekStartDate        )

    database.add(db_mealplan)
    database.flush()
    database.refresh(db_mealplan)

    if mealplan_data.plannedMeals:
        # Validate that all PlannedMeal IDs exist
        for related_plannedmeal_id in mealplan_data.plannedMeals:
            related_plannedmeal = database.query(PlannedMeal).filter(PlannedMeal.id == related_plannedmeal_id).first()
            if not related_plannedmeal:
                raise HTTPException(status_code=400, detail=f"PlannedMeal with id {related_plannedmeal_id} not found")

        # Update the related entities with the new foreign key
        database.query(PlannedMeal).filter(PlannedMeal.id.in_(mealplan_data.plannedMeals)).update(
            {PlannedMeal.mealPlan_id: db_mealplan.id}, synchronize_session=False
        )
        database.flush()




    plannedMeals_ids = database.query(PlannedMeal.id).filter(PlannedMeal.mealPlan_id == db_mealplan.id).all()
    response_data = {
        "mealplan": db_mealplan,
        "plannedMeals_ids": [x[0] for x in plannedMeals_ids]    }
    database.commit()
    database.refresh(db_mealplan)
    return response_data


@router.post("/mealplan/bulk/", response_model=None, tags=["MealPlan"])
async def bulk_create_mealplan(items: list[MealPlanCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple MealPlan entities at once"""
    if any(getattr(item, field, None) for item in items for field in ['plannedMeals']):
        raise HTTPException(status_code=422, detail="Bulk creation of MealPlan with relationships is not supported; use POST /mealplan/ to validate and persist its relationships")
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item

            db_mealplan = MealPlan(
                weekStartDate=item_data.weekStartDate            )
            database.add(db_mealplan)
            database.flush()  # Get ID without committing
            created_items.append(db_mealplan.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of MealPlan failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} MealPlan entities"
    }


@router.delete("/mealplan/bulk/", response_model=None, tags=["MealPlan"])
async def bulk_delete_mealplan(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple MealPlan entities at once"""
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_mealplan = database.query(MealPlan).filter(MealPlan.id == item_id).first()
        if db_mealplan:
            conflict = mealplan_delete_conflict(db_mealplan)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete MealPlan " + str(item_id) + ": " + conflict)
            database.delete(db_mealplan)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} MealPlan entities"
    }

@router.put("/mealplan/{mealplan_id}/", response_model=None, tags=["MealPlan"])
async def update_mealplan(mealplan_id: int, mealplan_data: MealPlanCreate, database: Session = Depends(get_db)) -> MealPlan:
    db_mealplan = database.query(MealPlan).filter(MealPlan.id == mealplan_id).first()
    if db_mealplan is None:
        raise HTTPException(status_code=404, detail="MealPlan not found")

    setattr(db_mealplan, 'weekStartDate', mealplan_data.weekStartDate)
    if mealplan_data.plannedMeals is not None:
        requested_plannedMeals = set(mealplan_data.plannedMeals)
        current_plannedMeals = {
            getattr(item, 'id')
            for item in database.query(PlannedMeal).filter(PlannedMeal.mealPlan_id == db_mealplan.id).all()
        }
        plannedMeals_to_detach = current_plannedMeals - requested_plannedMeals
        if plannedMeals_to_detach:
            raise HTTPException(status_code=409, detail="PlannedMeal " + ", ".join(str(item) for item in sorted(plannedMeals_to_detach)) + " requires a mealPlan: reassign it instead of removing it")
        plannedMeals_to_attach = requested_plannedMeals - current_plannedMeals
        for related_plannedmeal_id in plannedMeals_to_attach:
            related_plannedmeal = database.query(PlannedMeal).filter(PlannedMeal.id == related_plannedmeal_id).first()
            if not related_plannedmeal:
                raise HTTPException(status_code=400, detail="PlannedMeal with id " + str(related_plannedmeal_id) + " not found")
        if plannedMeals_to_attach:
            database.query(PlannedMeal).filter(PlannedMeal.id.in_(plannedMeals_to_attach)).update(
                {PlannedMeal.mealPlan_id: db_mealplan.id}, synchronize_session=False
            )
    database.commit()
    database.refresh(db_mealplan)

    plannedMeals_ids = database.query(PlannedMeal.id).filter(PlannedMeal.mealPlan_id == db_mealplan.id).all()
    response_data = {
        "mealplan": db_mealplan,
        "plannedMeals_ids": [x[0] for x in plannedMeals_ids]    }
    return response_data


def mealplan_delete_conflict(db_mealplan, deleting=None, wholes=()):
    """Why this MealPlan cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_mealplan)
        deleting = [db_mealplan] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    if any(whole is db_mealplan for whole in wholes):
        return "MealPlan " + str(getattr(db_mealplan, 'id')) + " is one of its own parts"
    from routers.plannedmeal import plannedmeal_delete_conflict
    parts_plannedMeals = db_mealplan.plannedMeals
    for part in (list(parts_plannedMeals) if isinstance(parts_plannedMeals, list) else [item for item in [parts_plannedMeals] if item is not None]):
        conflict = plannedmeal_delete_conflict(part, deleting, wholes + (db_mealplan,))
        if conflict:
            return "PlannedMeal " + str(getattr(part, 'id')) + " would be deleted with it, and " + conflict
    return None


@router.delete("/mealplan/{mealplan_id}/", response_model=None, tags=["MealPlan"])
async def delete_mealplan(mealplan_id: int, database: Session = Depends(get_db)):
    db_mealplan = database.query(MealPlan).filter(MealPlan.id == mealplan_id).first()
    if db_mealplan is None:
        raise HTTPException(status_code=404, detail="MealPlan not found")
    conflict = mealplan_delete_conflict(db_mealplan)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete MealPlan " + str(mealplan_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_mealplan = {
        attr.key: getattr(db_mealplan, attr.key)
        for attr in db_mealplan.__mapper__.column_attrs
    }
    database.delete(db_mealplan)
    database.commit()
    return deleted_mealplan


@router.get("/mealplan/{mealplan_id}/plannedMeals/", response_model=None, tags=["MealPlan Relationships"])
async def get_plannedMeals_of_mealplan(mealplan_id: int, database: Session = Depends(get_db)):
    """Get all PlannedMeal entities related to this MealPlan through plannedMeals"""
    db_mealplan = database.query(MealPlan).filter(MealPlan.id == mealplan_id).first()
    if db_mealplan is None:
        raise HTTPException(status_code=404, detail="MealPlan not found")

    plannedMeals_list = database.query(PlannedMeal).filter(PlannedMeal.mealPlan_id == mealplan_id).all()

    return {
        "mealplan_id": mealplan_id,
        "plannedMeals_count": len(plannedMeals_list),
        "plannedMeals": plannedMeals_list
    }


