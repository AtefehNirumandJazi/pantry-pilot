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


@router.get("/ingredient/", response_model=None, tags=["Ingredient"])
def get_all_ingredient(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(Ingredient)
        query = query.options(joinedload(Ingredient.pantryItems))
        ingredient_list = query.all()

        # Serialize with relationships included
        result = []
        for db_ingredient in ingredient_list:
            item_dict = db_ingredient.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)
            if db_ingredient.pantryItems:
                related_obj = db_ingredient.pantryItems
                related_dict = related_obj.__dict__.copy()
                related_dict.pop('_sa_instance_state', None)
                item_dict['pantryItems'] = related_dict
            else:
                item_dict['pantryItems'] = None

            # Add many-to-many and one-to-many relationship objects (full details)
            related_recipeingredient_list = database.query(RecipeIngredient).filter(RecipeIngredient.ingredient_id == db_ingredient.id).all()
            item_dict['recipeIngredientEntries'] = []
            for related_recipeingredient_obj in related_recipeingredient_list:
                related_recipeingredient_dict = related_recipeingredient_obj.__dict__.copy()
                related_recipeingredient_dict.pop('_sa_instance_state', None)
                item_dict['recipeIngredientEntries'].append(related_recipeingredient_dict)

            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(Ingredient).all()


@router.get("/ingredient/count/", response_model=None, tags=["Ingredient"])
def get_count_ingredient(database: Session = Depends(get_db)) -> dict:
    """Get the total count of Ingredient entities"""
    count = database.query(Ingredient).count()
    return {"count": count}


@router.get("/ingredient/paginated/", response_model=None, tags=["Ingredient"])
def get_paginated_ingredient(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of Ingredient entities"""
    total = database.query(Ingredient).count()
    ingredient_list = database.query(Ingredient).offset(skip).limit(limit).all()
    # By default, return flat entities (for charts/widgets)
    # Use detailed=true to get entities with relationships
    if not detailed:
        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "data": ingredient_list
        }

    result = []
    for db_ingredient in ingredient_list:
        recipeIngredientEntries_ids = database.query(RecipeIngredient.id).filter(RecipeIngredient.ingredient_id == db_ingredient.id).all()
        item_data = {
            "ingredient": db_ingredient,
            "recipeIngredientEntries_ids": [x[0] for x in recipeIngredientEntries_ids]        }
        result.append(item_data)
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": result
    }
@router.get("/ingredient/search/", response_model=None, tags=["Ingredient"])
def search_ingredient(
    alternateNames: str = None,
    defaultUnit: str = None,
    name: str = None,
    database: Session = Depends(get_db)
) -> list:
    """Search Ingredient entities by attributes"""
    query = database.query(Ingredient)

    if alternateNames is not None:
        query = query.filter(Ingredient.alternateNames.ilike(f"%{alternateNames}%"))
    if defaultUnit is not None:
        query = query.filter(Ingredient.defaultUnit.ilike(f"%{defaultUnit}%"))
    if name is not None:
        query = query.filter(Ingredient.name.ilike(f"%{name}%"))

    results = query.all()
    return results


@router.get("/ingredient/{ingredient_id}/", response_model=None, tags=["Ingredient"])
async def get_ingredient(ingredient_id: int, database: Session = Depends(get_db)) -> Ingredient:
    db_ingredient = database.query(Ingredient).filter(Ingredient.id == ingredient_id).first()
    if db_ingredient is None:
        raise HTTPException(status_code=404, detail="Ingredient not found")

    recipeIngredientEntries_ids = database.query(RecipeIngredient.id).filter(RecipeIngredient.ingredient_id == db_ingredient.id).all()
    response_data = {
        "ingredient": db_ingredient,
        "recipeIngredientEntries_ids": [x[0] for x in recipeIngredientEntries_ids]}
    return response_data



@router.post("/ingredient/", response_model=None, tags=["Ingredient"])
async def create_ingredient(ingredient_data: IngredientCreate, database: Session = Depends(get_db)) -> Ingredient:

    if ingredient_data.pantryItems is not None:
        related_pantryItems = database.query(PantryItem).filter(PantryItem.id == ingredient_data.pantryItems).first()
        if not related_pantryItems:
            raise HTTPException(status_code=400, detail="PantryItem not found")
    else:
        raise HTTPException(status_code=400, detail="PantryItem ID is required")

    db_ingredient = Ingredient(
        alternateNames=ingredient_data.alternateNames,        defaultUnit=ingredient_data.defaultUnit,        name=ingredient_data.name,        pantryItems_id=ingredient_data.pantryItems        )

    database.add(db_ingredient)
    database.flush()
    database.refresh(db_ingredient)

    if ingredient_data.recipeIngredientEntries:
        # Validate that all RecipeIngredient IDs exist
        for related_recipeingredient_id in ingredient_data.recipeIngredientEntries:
            related_recipeingredient = database.query(RecipeIngredient).filter(RecipeIngredient.id == related_recipeingredient_id).first()
            if not related_recipeingredient:
                raise HTTPException(status_code=400, detail=f"RecipeIngredient with id {related_recipeingredient_id} not found")

        # Update the related entities with the new foreign key
        database.query(RecipeIngredient).filter(RecipeIngredient.id.in_(ingredient_data.recipeIngredientEntries)).update(
            {RecipeIngredient.ingredient_id: db_ingredient.id}, synchronize_session=False
        )
        database.flush()




    recipeIngredientEntries_ids = database.query(RecipeIngredient.id).filter(RecipeIngredient.ingredient_id == db_ingredient.id).all()
    response_data = {
        "ingredient": db_ingredient,
        "recipeIngredientEntries_ids": [x[0] for x in recipeIngredientEntries_ids]    }
    database.commit()
    database.refresh(db_ingredient)
    return response_data


@router.post("/ingredient/bulk/", response_model=None, tags=["Ingredient"])
async def bulk_create_ingredient(items: list[IngredientCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple Ingredient entities at once"""
    if any(getattr(item, field, None) for item in items for field in ['recipeIngredientEntries']):
        raise HTTPException(status_code=422, detail="Bulk creation of Ingredient with relationships is not supported; use POST /ingredient/ to validate and persist its relationships")
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item
            if not item_data.pantryItems:
                raise ValueError("PantryItem ID is required")

            db_ingredient = Ingredient(
                alternateNames=item_data.alternateNames,                defaultUnit=item_data.defaultUnit,                name=item_data.name,                pantryItems_id=item_data.pantryItems            )
            database.add(db_ingredient)
            database.flush()  # Get ID without committing
            created_items.append(db_ingredient.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of Ingredient failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} Ingredient entities"
    }


@router.delete("/ingredient/bulk/", response_model=None, tags=["Ingredient"])
async def bulk_delete_ingredient(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple Ingredient entities at once"""
    # Aggregate deletion must account for every related lower bound. Until it
    # shares that validation, use the guarded individual delete endpoint.
    if ids:
        raise HTTPException(status_code=409, detail="Bulk deletion of Ingredient can violate required relationships and is not supported; use the individual DELETE /ingredient/ endpoint")
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_ingredient = database.query(Ingredient).filter(Ingredient.id == item_id).first()
        if db_ingredient:
            conflict = ingredient_delete_conflict(db_ingredient)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete Ingredient " + str(item_id) + ": " + conflict)
            database.delete(db_ingredient)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} Ingredient entities"
    }

@router.put("/ingredient/{ingredient_id}/", response_model=None, tags=["Ingredient"])
async def update_ingredient(ingredient_id: int, ingredient_data: IngredientCreate, database: Session = Depends(get_db)) -> Ingredient:
    db_ingredient = database.query(Ingredient).filter(Ingredient.id == ingredient_id).first()
    if db_ingredient is None:
        raise HTTPException(status_code=404, detail="Ingredient not found")

    setattr(db_ingredient, 'alternateNames', ingredient_data.alternateNames)
    setattr(db_ingredient, 'defaultUnit', ingredient_data.defaultUnit)
    setattr(db_ingredient, 'name', ingredient_data.name)
    if ingredient_data.pantryItems is not None:
        related_pantryItems = database.query(PantryItem).filter(PantryItem.id == ingredient_data.pantryItems).first()
        if not related_pantryItems:
            raise HTTPException(status_code=400, detail="PantryItem not found")
        setattr(db_ingredient, 'pantryItems_id', ingredient_data.pantryItems)
    if ingredient_data.recipeIngredientEntries is not None:
        requested_recipeIngredientEntries = set(ingredient_data.recipeIngredientEntries)
        current_recipeIngredientEntries = {
            getattr(item, 'id')
            for item in database.query(RecipeIngredient).filter(RecipeIngredient.ingredient_id == db_ingredient.id).all()
        }
        recipeIngredientEntries_to_detach = current_recipeIngredientEntries - requested_recipeIngredientEntries
        if recipeIngredientEntries_to_detach:
            raise HTTPException(status_code=409, detail="RecipeIngredient " + ", ".join(str(item) for item in sorted(recipeIngredientEntries_to_detach)) + " requires a ingredient: reassign it instead of removing it")
        recipeIngredientEntries_to_attach = requested_recipeIngredientEntries - current_recipeIngredientEntries
        for related_recipeingredient_id in recipeIngredientEntries_to_attach:
            related_recipeingredient = database.query(RecipeIngredient).filter(RecipeIngredient.id == related_recipeingredient_id).first()
            if not related_recipeingredient:
                raise HTTPException(status_code=400, detail="RecipeIngredient with id " + str(related_recipeingredient_id) + " not found")
        if recipeIngredientEntries_to_attach:
            database.query(RecipeIngredient).filter(RecipeIngredient.id.in_(recipeIngredientEntries_to_attach)).update(
                {RecipeIngredient.ingredient_id: db_ingredient.id}, synchronize_session=False
            )
    database.commit()
    database.refresh(db_ingredient)

    recipeIngredientEntries_ids = database.query(RecipeIngredient.id).filter(RecipeIngredient.ingredient_id == db_ingredient.id).all()
    response_data = {
        "ingredient": db_ingredient,
        "recipeIngredientEntries_ids": [x[0] for x in recipeIngredientEntries_ids]    }
    return response_data


def ingredient_delete_conflict(db_ingredient, deleting=None, wholes=()):
    """Why this Ingredient cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_ingredient)
        deleting = [db_ingredient] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    related_recipeIngredientEntries = db_ingredient.recipeIngredientEntries
    for related in (list(related_recipeIngredientEntries) if isinstance(related_recipeIngredientEntries, list) else [item for item in [related_recipeIngredientEntries] if item is not None]):
        remaining = 0
        if related not in deleting and remaining < 1:
            return "RecipeIngredient " + str(getattr(related, 'id')) + " requires at least 1 ingredient"
    return None


@router.delete("/ingredient/{ingredient_id}/", response_model=None, tags=["Ingredient"])
async def delete_ingredient(ingredient_id: int, database: Session = Depends(get_db)):
    db_ingredient = database.query(Ingredient).filter(Ingredient.id == ingredient_id).first()
    if db_ingredient is None:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    conflict = ingredient_delete_conflict(db_ingredient)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete Ingredient " + str(ingredient_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_ingredient = {
        attr.key: getattr(db_ingredient, attr.key)
        for attr in db_ingredient.__mapper__.column_attrs
    }
    database.delete(db_ingredient)
    database.commit()
    return deleted_ingredient


@router.get("/ingredient/{ingredient_id}/recipeIngredientEntries/", response_model=None, tags=["Ingredient Relationships"])
async def get_recipeIngredientEntries_of_ingredient(ingredient_id: int, database: Session = Depends(get_db)):
    """Get all RecipeIngredient entities related to this Ingredient through recipeIngredientEntries"""
    db_ingredient = database.query(Ingredient).filter(Ingredient.id == ingredient_id).first()
    if db_ingredient is None:
        raise HTTPException(status_code=404, detail="Ingredient not found")

    recipeIngredientEntries_list = database.query(RecipeIngredient).filter(RecipeIngredient.ingredient_id == ingredient_id).all()

    return {
        "ingredient_id": ingredient_id,
        "recipeIngredientEntries_count": len(recipeIngredientEntries_list),
        "recipeIngredientEntries": recipeIngredientEntries_list
    }


