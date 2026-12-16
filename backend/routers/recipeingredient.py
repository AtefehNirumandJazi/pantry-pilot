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


@router.get("/recipeingredient/", response_model=None, tags=["RecipeIngredient"])
def get_all_recipeingredient(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(RecipeIngredient)
        query = query.options(joinedload(RecipeIngredient.ingredient))
        query = query.options(joinedload(RecipeIngredient.recipe))
        recipeingredient_list = query.all()

        # Serialize with relationships included
        result = []
        for db_recipeingredient in recipeingredient_list:
            item_dict = db_recipeingredient.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)
            if db_recipeingredient.ingredient:
                related_obj = db_recipeingredient.ingredient
                related_dict = related_obj.__dict__.copy()
                related_dict.pop('_sa_instance_state', None)
                item_dict['ingredient'] = related_dict
            else:
                item_dict['ingredient'] = None
            if db_recipeingredient.recipe:
                related_obj = db_recipeingredient.recipe
                related_dict = related_obj.__dict__.copy()
                related_dict.pop('_sa_instance_state', None)
                item_dict['recipe'] = related_dict
            else:
                item_dict['recipe'] = None


            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(RecipeIngredient).all()


@router.get("/recipeingredient/count/", response_model=None, tags=["RecipeIngredient"])
def get_count_recipeingredient(database: Session = Depends(get_db)) -> dict:
    """Get the total count of RecipeIngredient entities"""
    count = database.query(RecipeIngredient).count()
    return {"count": count}


@router.get("/recipeingredient/paginated/", response_model=None, tags=["RecipeIngredient"])
def get_paginated_recipeingredient(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of RecipeIngredient entities"""
    total = database.query(RecipeIngredient).count()
    recipeingredient_list = database.query(RecipeIngredient).offset(skip).limit(limit).all()
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": recipeingredient_list
    }
@router.get("/recipeingredient/search/", response_model=None, tags=["RecipeIngredient"])
def search_recipeingredient(
    quantity: float = None,
    unit: str = None,
    database: Session = Depends(get_db)
) -> list:
    """Search RecipeIngredient entities by attributes"""
    query = database.query(RecipeIngredient)

    if quantity is not None:
        query = query.filter(RecipeIngredient.quantity == quantity)
    if unit is not None:
        query = query.filter(RecipeIngredient.unit.ilike(f"%{unit}%"))

    results = query.all()
    return results


@router.get("/recipeingredient/{recipeingredient_id}/", response_model=None, tags=["RecipeIngredient"])
async def get_recipeingredient(recipeingredient_id: int, database: Session = Depends(get_db)) -> RecipeIngredient:
    db_recipeingredient = database.query(RecipeIngredient).filter(RecipeIngredient.id == recipeingredient_id).first()
    if db_recipeingredient is None:
        raise HTTPException(status_code=404, detail="RecipeIngredient not found")

    response_data = {
        "recipeingredient": db_recipeingredient,
}
    return response_data



@router.post("/recipeingredient/", response_model=None, tags=["RecipeIngredient"])
async def create_recipeingredient(recipeingredient_data: RecipeIngredientCreate, database: Session = Depends(get_db)) -> RecipeIngredient:

    if recipeingredient_data.ingredient is not None:
        related_ingredient = database.query(Ingredient).filter(Ingredient.id == recipeingredient_data.ingredient).first()
        if not related_ingredient:
            raise HTTPException(status_code=400, detail="Ingredient not found")
    else:
        raise HTTPException(status_code=400, detail="Ingredient ID is required")
    if recipeingredient_data.recipe is not None:
        related_recipe = database.query(Recipe).filter(Recipe.id == recipeingredient_data.recipe).first()
        if not related_recipe:
            raise HTTPException(status_code=400, detail="Recipe not found")
    else:
        raise HTTPException(status_code=400, detail="Recipe ID is required")

    db_recipeingredient = RecipeIngredient(
        quantity=recipeingredient_data.quantity,        unit=recipeingredient_data.unit,        ingredient_id=recipeingredient_data.ingredient,        recipe_id=recipeingredient_data.recipe        )

    database.add(db_recipeingredient)
    database.flush()
    database.refresh(db_recipeingredient)





    database.commit()
    database.refresh(db_recipeingredient)
    return db_recipeingredient


@router.post("/recipeingredient/bulk/", response_model=None, tags=["RecipeIngredient"])
async def bulk_create_recipeingredient(items: list[RecipeIngredientCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple RecipeIngredient entities at once"""
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item
            if not item_data.ingredient:
                raise ValueError("Ingredient ID is required")
            if not item_data.recipe:
                raise ValueError("Recipe ID is required")

            db_recipeingredient = RecipeIngredient(
                quantity=item_data.quantity,                unit=item_data.unit,                ingredient_id=item_data.ingredient,                recipe_id=item_data.recipe            )
            database.add(db_recipeingredient)
            database.flush()  # Get ID without committing
            created_items.append(db_recipeingredient.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of RecipeIngredient failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} RecipeIngredient entities"
    }


@router.delete("/recipeingredient/bulk/", response_model=None, tags=["RecipeIngredient"])
async def bulk_delete_recipeingredient(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple RecipeIngredient entities at once"""
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_recipeingredient = database.query(RecipeIngredient).filter(RecipeIngredient.id == item_id).first()
        if db_recipeingredient:
            conflict = recipeingredient_delete_conflict(db_recipeingredient)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete RecipeIngredient " + str(item_id) + ": " + conflict)
            database.delete(db_recipeingredient)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} RecipeIngredient entities"
    }

@router.put("/recipeingredient/{recipeingredient_id}/", response_model=None, tags=["RecipeIngredient"])
async def update_recipeingredient(recipeingredient_id: int, recipeingredient_data: RecipeIngredientCreate, database: Session = Depends(get_db)) -> RecipeIngredient:
    db_recipeingredient = database.query(RecipeIngredient).filter(RecipeIngredient.id == recipeingredient_id).first()
    if db_recipeingredient is None:
        raise HTTPException(status_code=404, detail="RecipeIngredient not found")

    setattr(db_recipeingredient, 'quantity', recipeingredient_data.quantity)
    setattr(db_recipeingredient, 'unit', recipeingredient_data.unit)
    if recipeingredient_data.ingredient is not None:
        related_ingredient = database.query(Ingredient).filter(Ingredient.id == recipeingredient_data.ingredient).first()
        if not related_ingredient:
            raise HTTPException(status_code=400, detail="Ingredient not found")
        setattr(db_recipeingredient, 'ingredient_id', recipeingredient_data.ingredient)
    if recipeingredient_data.recipe is not None:
        related_recipe = database.query(Recipe).filter(Recipe.id == recipeingredient_data.recipe).first()
        if not related_recipe:
            raise HTTPException(status_code=400, detail="Recipe not found")
        setattr(db_recipeingredient, 'recipe_id', recipeingredient_data.recipe)
    database.commit()
    database.refresh(db_recipeingredient)

    return db_recipeingredient


def recipeingredient_delete_conflict(db_recipeingredient, deleting=None, wholes=()):
    """Why this RecipeIngredient cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_recipeingredient)
        deleting = [db_recipeingredient] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    return None


@router.delete("/recipeingredient/{recipeingredient_id}/", response_model=None, tags=["RecipeIngredient"])
async def delete_recipeingredient(recipeingredient_id: int, database: Session = Depends(get_db)):
    db_recipeingredient = database.query(RecipeIngredient).filter(RecipeIngredient.id == recipeingredient_id).first()
    if db_recipeingredient is None:
        raise HTTPException(status_code=404, detail="RecipeIngredient not found")
    conflict = recipeingredient_delete_conflict(db_recipeingredient)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete RecipeIngredient " + str(recipeingredient_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_recipeingredient = {
        attr.key: getattr(db_recipeingredient, attr.key)
        for attr in db_recipeingredient.__mapper__.column_attrs
    }
    database.delete(db_recipeingredient)
    database.commit()
    return deleted_recipeingredient



