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


@router.get("/plannedmeal/", response_model=None, tags=["PlannedMeal"])
def get_all_plannedmeal(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(PlannedMeal)
        query = query.options(joinedload(PlannedMeal.mealPlan))
        query = query.options(joinedload(PlannedMeal.plannedMealRecipe))
        plannedmeal_list = query.all()

        # Serialize with relationships included
        result = []
        for db_plannedmeal in plannedmeal_list:
            item_dict = db_plannedmeal.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)
            if db_plannedmeal.mealPlan:
                related_obj = db_plannedmeal.mealPlan
                related_dict = related_obj.__dict__.copy()
                related_dict.pop('_sa_instance_state', None)
                item_dict['mealPlan'] = related_dict
            else:
                item_dict['mealPlan'] = None
            if db_plannedmeal.plannedMealRecipe:
                related_obj = db_plannedmeal.plannedMealRecipe
                related_dict = related_obj.__dict__.copy()
                related_dict.pop('_sa_instance_state', None)
                item_dict['plannedMealRecipe'] = related_dict
            else:
                item_dict['plannedMealRecipe'] = None


            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(PlannedMeal).all()


@router.get("/plannedmeal/count/", response_model=None, tags=["PlannedMeal"])
def get_count_plannedmeal(database: Session = Depends(get_db)) -> dict:
    """Get the total count of PlannedMeal entities"""
    count = database.query(PlannedMeal).count()
    return {"count": count}


@router.get("/plannedmeal/paginated/", response_model=None, tags=["PlannedMeal"])
def get_paginated_plannedmeal(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of PlannedMeal entities"""
    total = database.query(PlannedMeal).count()
    plannedmeal_list = database.query(PlannedMeal).offset(skip).limit(limit).all()
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": plannedmeal_list
    }


@router.get("/plannedmeal/{plannedmeal_id}/", response_model=None, tags=["PlannedMeal"])
async def get_plannedmeal(plannedmeal_id: int, database: Session = Depends(get_db)) -> PlannedMeal:
    db_plannedmeal = database.query(PlannedMeal).filter(PlannedMeal.id == plannedmeal_id).first()
    if db_plannedmeal is None:
        raise HTTPException(status_code=404, detail="PlannedMeal not found")

    response_data = {
        "plannedmeal": db_plannedmeal,
}
    return response_data



@router.post("/plannedmeal/", response_model=None, tags=["PlannedMeal"])
async def create_plannedmeal(plannedmeal_data: PlannedMealCreate, database: Session = Depends(get_db)) -> PlannedMeal:

    if plannedmeal_data.mealPlan is not None:
        related_mealPlan = database.query(MealPlan).filter(MealPlan.id == plannedmeal_data.mealPlan).first()
        if not related_mealPlan:
            raise HTTPException(status_code=400, detail="MealPlan not found")
    else:
        raise HTTPException(status_code=400, detail="MealPlan ID is required")
    if plannedmeal_data.plannedMealRecipe is not None:
        related_plannedMealRecipe = database.query(Recipe).filter(Recipe.id == plannedmeal_data.plannedMealRecipe).first()
        if not related_plannedMealRecipe:
            raise HTTPException(status_code=400, detail="Recipe not found")
    else:
        raise HTTPException(status_code=400, detail="Recipe ID is required")

    db_plannedmeal = PlannedMeal(
        date=plannedmeal_data.date,        mealPlan_id=plannedmeal_data.mealPlan,        plannedMealRecipe_id=plannedmeal_data.plannedMealRecipe        )

    database.add(db_plannedmeal)
    database.flush()
    database.refresh(db_plannedmeal)





    database.commit()
    database.refresh(db_plannedmeal)
    return db_plannedmeal


@router.post("/plannedmeal/bulk/", response_model=None, tags=["PlannedMeal"])
async def bulk_create_plannedmeal(items: list[PlannedMealCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple PlannedMeal entities at once"""
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item
            if not item_data.mealPlan:
                raise ValueError("MealPlan ID is required")
            if not item_data.plannedMealRecipe:
                raise ValueError("Recipe ID is required")

            db_plannedmeal = PlannedMeal(
                date=item_data.date,                mealPlan_id=item_data.mealPlan,                plannedMealRecipe_id=item_data.plannedMealRecipe            )
            database.add(db_plannedmeal)
            database.flush()  # Get ID without committing
            created_items.append(db_plannedmeal.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of PlannedMeal failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} PlannedMeal entities"
    }


@router.delete("/plannedmeal/bulk/", response_model=None, tags=["PlannedMeal"])
async def bulk_delete_plannedmeal(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple PlannedMeal entities at once"""
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_plannedmeal = database.query(PlannedMeal).filter(PlannedMeal.id == item_id).first()
        if db_plannedmeal:
            conflict = plannedmeal_delete_conflict(db_plannedmeal)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete PlannedMeal " + str(item_id) + ": " + conflict)
            database.delete(db_plannedmeal)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} PlannedMeal entities"
    }

@router.put("/plannedmeal/{plannedmeal_id}/", response_model=None, tags=["PlannedMeal"])
async def update_plannedmeal(plannedmeal_id: int, plannedmeal_data: PlannedMealCreate, database: Session = Depends(get_db)) -> PlannedMeal:
    db_plannedmeal = database.query(PlannedMeal).filter(PlannedMeal.id == plannedmeal_id).first()
    if db_plannedmeal is None:
        raise HTTPException(status_code=404, detail="PlannedMeal not found")

    setattr(db_plannedmeal, 'date', plannedmeal_data.date)
    if plannedmeal_data.mealPlan is not None:
        related_mealPlan = database.query(MealPlan).filter(MealPlan.id == plannedmeal_data.mealPlan).first()
        if not related_mealPlan:
            raise HTTPException(status_code=400, detail="MealPlan not found")
        setattr(db_plannedmeal, 'mealPlan_id', plannedmeal_data.mealPlan)
    if plannedmeal_data.plannedMealRecipe is not None:
        related_plannedMealRecipe = database.query(Recipe).filter(Recipe.id == plannedmeal_data.plannedMealRecipe).first()
        if not related_plannedMealRecipe:
            raise HTTPException(status_code=400, detail="Recipe not found")
        setattr(db_plannedmeal, 'plannedMealRecipe_id', plannedmeal_data.plannedMealRecipe)
    database.commit()
    database.refresh(db_plannedmeal)

    return db_plannedmeal


def plannedmeal_delete_conflict(db_plannedmeal, deleting=None, wholes=()):
    """Why this PlannedMeal cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_plannedmeal)
        deleting = [db_plannedmeal] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    return None


@router.delete("/plannedmeal/{plannedmeal_id}/", response_model=None, tags=["PlannedMeal"])
async def delete_plannedmeal(plannedmeal_id: int, database: Session = Depends(get_db)):
    db_plannedmeal = database.query(PlannedMeal).filter(PlannedMeal.id == plannedmeal_id).first()
    if db_plannedmeal is None:
        raise HTTPException(status_code=404, detail="PlannedMeal not found")
    conflict = plannedmeal_delete_conflict(db_plannedmeal)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete PlannedMeal " + str(plannedmeal_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_plannedmeal = {
        attr.key: getattr(db_plannedmeal, attr.key)
        for attr in db_plannedmeal.__mapper__.column_attrs
    }
    database.delete(db_plannedmeal)
    database.commit()
    return deleted_plannedmeal



