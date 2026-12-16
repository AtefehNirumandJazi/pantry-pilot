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


@router.get("/pantryitem/", response_model=None, tags=["PantryItem"])
def get_all_pantryitem(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(PantryItem)
        pantryitem_list = query.all()

        # Serialize with relationships included
        result = []
        for db_pantryitem in pantryitem_list:
            item_dict = db_pantryitem.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)

            # Add many-to-many and one-to-many relationship objects (full details)
            related_ingredient_list = database.query(Ingredient).filter(Ingredient.pantryItems_id == db_pantryitem.id).all()
            item_dict['ingredient'] = []
            for related_ingredient_obj in related_ingredient_list:
                related_ingredient_dict = related_ingredient_obj.__dict__.copy()
                related_ingredient_dict.pop('_sa_instance_state', None)
                item_dict['ingredient'].append(related_ingredient_dict)

            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(PantryItem).all()


@router.get("/pantryitem/count/", response_model=None, tags=["PantryItem"])
def get_count_pantryitem(database: Session = Depends(get_db)) -> dict:
    """Get the total count of PantryItem entities"""
    count = database.query(PantryItem).count()
    return {"count": count}


@router.get("/pantryitem/paginated/", response_model=None, tags=["PantryItem"])
def get_paginated_pantryitem(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of PantryItem entities"""
    total = database.query(PantryItem).count()
    pantryitem_list = database.query(PantryItem).offset(skip).limit(limit).all()
    # By default, return flat entities (for charts/widgets)
    # Use detailed=true to get entities with relationships
    if not detailed:
        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "data": pantryitem_list
        }

    result = []
    for db_pantryitem in pantryitem_list:
        ingredient_ids = database.query(Ingredient.id).filter(Ingredient.pantryItems_id == db_pantryitem.id).all()
        item_data = {
            "pantryitem": db_pantryitem,
            "ingredient_ids": [x[0] for x in ingredient_ids]        }
        result.append(item_data)
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": result
    }
@router.get("/pantryitem/search/", response_model=None, tags=["PantryItem"])
def search_pantryitem(
    quantity: float = None,
    unit: str = None,
    database: Session = Depends(get_db)
) -> list:
    """Search PantryItem entities by attributes"""
    query = database.query(PantryItem)

    if quantity is not None:
        query = query.filter(PantryItem.quantity == quantity)
    if unit is not None:
        query = query.filter(PantryItem.unit.ilike(f"%{unit}%"))

    results = query.all()
    return results


@router.get("/pantryitem/{pantryitem_id}/", response_model=None, tags=["PantryItem"])
async def get_pantryitem(pantryitem_id: int, database: Session = Depends(get_db)) -> PantryItem:
    db_pantryitem = database.query(PantryItem).filter(PantryItem.id == pantryitem_id).first()
    if db_pantryitem is None:
        raise HTTPException(status_code=404, detail="PantryItem not found")

    ingredient_ids = database.query(Ingredient.id).filter(Ingredient.pantryItems_id == db_pantryitem.id).all()
    response_data = {
        "pantryitem": db_pantryitem,
        "ingredient_ids": [x[0] for x in ingredient_ids]}
    return response_data



@router.post("/pantryitem/", response_model=None, tags=["PantryItem"])
async def create_pantryitem(pantryitem_data: PantryItemCreate, database: Session = Depends(get_db)) -> PantryItem:


    db_pantryitem = PantryItem(
        expiryDate=pantryitem_data.expiryDate,        quantity=pantryitem_data.quantity,        unit=pantryitem_data.unit        )

    database.add(db_pantryitem)
    database.flush()
    database.refresh(db_pantryitem)

    if pantryitem_data.ingredient:
        # Validate that all Ingredient IDs exist
        for related_ingredient_id in pantryitem_data.ingredient:
            related_ingredient = database.query(Ingredient).filter(Ingredient.id == related_ingredient_id).first()
            if not related_ingredient:
                raise HTTPException(status_code=400, detail=f"Ingredient with id {related_ingredient_id} not found")

        # Update the related entities with the new foreign key
        database.query(Ingredient).filter(Ingredient.id.in_(pantryitem_data.ingredient)).update(
            {Ingredient.pantryItems_id: db_pantryitem.id}, synchronize_session=False
        )
        database.flush()




    ingredient_ids = database.query(Ingredient.id).filter(Ingredient.pantryItems_id == db_pantryitem.id).all()
    response_data = {
        "pantryitem": db_pantryitem,
        "ingredient_ids": [x[0] for x in ingredient_ids]    }
    database.commit()
    database.refresh(db_pantryitem)
    return response_data


@router.post("/pantryitem/bulk/", response_model=None, tags=["PantryItem"])
async def bulk_create_pantryitem(items: list[PantryItemCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple PantryItem entities at once"""
    if any(getattr(item, field, None) for item in items for field in ['ingredient']):
        raise HTTPException(status_code=422, detail="Bulk creation of PantryItem with relationships is not supported; use POST /pantryitem/ to validate and persist its relationships")
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item

            db_pantryitem = PantryItem(
                expiryDate=item_data.expiryDate,                quantity=item_data.quantity,                unit=item_data.unit            )
            database.add(db_pantryitem)
            database.flush()  # Get ID without committing
            created_items.append(db_pantryitem.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of PantryItem failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} PantryItem entities"
    }


@router.delete("/pantryitem/bulk/", response_model=None, tags=["PantryItem"])
async def bulk_delete_pantryitem(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple PantryItem entities at once"""
    # Aggregate deletion must account for every related lower bound. Until it
    # shares that validation, use the guarded individual delete endpoint.
    if ids:
        raise HTTPException(status_code=409, detail="Bulk deletion of PantryItem can violate required relationships and is not supported; use the individual DELETE /pantryitem/ endpoint")
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_pantryitem = database.query(PantryItem).filter(PantryItem.id == item_id).first()
        if db_pantryitem:
            conflict = pantryitem_delete_conflict(db_pantryitem)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete PantryItem " + str(item_id) + ": " + conflict)
            database.delete(db_pantryitem)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} PantryItem entities"
    }

@router.put("/pantryitem/{pantryitem_id}/", response_model=None, tags=["PantryItem"])
async def update_pantryitem(pantryitem_id: int, pantryitem_data: PantryItemCreate, database: Session = Depends(get_db)) -> PantryItem:
    db_pantryitem = database.query(PantryItem).filter(PantryItem.id == pantryitem_id).first()
    if db_pantryitem is None:
        raise HTTPException(status_code=404, detail="PantryItem not found")

    setattr(db_pantryitem, 'expiryDate', pantryitem_data.expiryDate)
    setattr(db_pantryitem, 'quantity', pantryitem_data.quantity)
    setattr(db_pantryitem, 'unit', pantryitem_data.unit)
    if pantryitem_data.ingredient is not None:
        requested_ingredient = set(pantryitem_data.ingredient)
        current_ingredient = {
            getattr(item, 'id')
            for item in database.query(Ingredient).filter(Ingredient.pantryItems_id == db_pantryitem.id).all()
        }
        ingredient_to_detach = current_ingredient - requested_ingredient
        if ingredient_to_detach:
            raise HTTPException(status_code=409, detail="Ingredient " + ", ".join(str(item) for item in sorted(ingredient_to_detach)) + " requires a pantryItems: reassign it instead of removing it")
        ingredient_to_attach = requested_ingredient - current_ingredient
        for related_ingredient_id in ingredient_to_attach:
            related_ingredient = database.query(Ingredient).filter(Ingredient.id == related_ingredient_id).first()
            if not related_ingredient:
                raise HTTPException(status_code=400, detail="Ingredient with id " + str(related_ingredient_id) + " not found")
        if ingredient_to_attach:
            database.query(Ingredient).filter(Ingredient.id.in_(ingredient_to_attach)).update(
                {Ingredient.pantryItems_id: db_pantryitem.id}, synchronize_session=False
            )
    database.commit()
    database.refresh(db_pantryitem)

    ingredient_ids = database.query(Ingredient.id).filter(Ingredient.pantryItems_id == db_pantryitem.id).all()
    response_data = {
        "pantryitem": db_pantryitem,
        "ingredient_ids": [x[0] for x in ingredient_ids]    }
    return response_data


def pantryitem_delete_conflict(db_pantryitem, deleting=None, wholes=()):
    """Why this PantryItem cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_pantryitem)
        deleting = [db_pantryitem] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    related_ingredient = db_pantryitem.ingredient
    for related in (list(related_ingredient) if isinstance(related_ingredient, list) else [item for item in [related_ingredient] if item is not None]):
        remaining = 0
        if related not in deleting and remaining < 1:
            return "Ingredient " + str(getattr(related, 'id')) + " requires at least 1 pantryItems"
    return None


@router.delete("/pantryitem/{pantryitem_id}/", response_model=None, tags=["PantryItem"])
async def delete_pantryitem(pantryitem_id: int, database: Session = Depends(get_db)):
    db_pantryitem = database.query(PantryItem).filter(PantryItem.id == pantryitem_id).first()
    if db_pantryitem is None:
        raise HTTPException(status_code=404, detail="PantryItem not found")
    conflict = pantryitem_delete_conflict(db_pantryitem)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete PantryItem " + str(pantryitem_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_pantryitem = {
        attr.key: getattr(db_pantryitem, attr.key)
        for attr in db_pantryitem.__mapper__.column_attrs
    }
    database.delete(db_pantryitem)
    database.commit()
    return deleted_pantryitem


@router.get("/pantryitem/{pantryitem_id}/ingredient/", response_model=None, tags=["PantryItem Relationships"])
async def get_ingredient_of_pantryitem(pantryitem_id: int, database: Session = Depends(get_db)):
    """Get all Ingredient entities related to this PantryItem through ingredient"""
    db_pantryitem = database.query(PantryItem).filter(PantryItem.id == pantryitem_id).first()
    if db_pantryitem is None:
        raise HTTPException(status_code=404, detail="PantryItem not found")

    ingredient_list = database.query(Ingredient).filter(Ingredient.pantryItems_id == pantryitem_id).all()

    return {
        "pantryitem_id": pantryitem_id,
        "ingredient_count": len(ingredient_list),
        "ingredient": ingredient_list
    }


