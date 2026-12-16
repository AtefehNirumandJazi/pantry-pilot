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


@router.get("/dietarylabel/", response_model=None, tags=["DietaryLabel"])
def get_all_dietarylabel(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(DietaryLabel)
        dietarylabel_list = query.all()

        # Serialize with relationships included
        result = []
        for db_dietarylabel in dietarylabel_list:
            item_dict = db_dietarylabel.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)

            # Add many-to-many and one-to-many relationship objects (full details)
            related_recipe_list = database.query(Recipe).join(dietarylabels, Recipe.id == dietarylabels.c["recipes"]).filter(dietarylabels.c["dietaryLabels"] == db_dietarylabel.id).all()
            item_dict['recipes'] = []
            for related_recipe_obj in related_recipe_list:
                related_recipe_dict = related_recipe_obj.__dict__.copy()
                related_recipe_dict.pop('_sa_instance_state', None)
                item_dict['recipes'].append(related_recipe_dict)

            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(DietaryLabel).all()


@router.get("/dietarylabel/count/", response_model=None, tags=["DietaryLabel"])
def get_count_dietarylabel(database: Session = Depends(get_db)) -> dict:
    """Get the total count of DietaryLabel entities"""
    count = database.query(DietaryLabel).count()
    return {"count": count}


@router.get("/dietarylabel/paginated/", response_model=None, tags=["DietaryLabel"])
def get_paginated_dietarylabel(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of DietaryLabel entities"""
    total = database.query(DietaryLabel).count()
    dietarylabel_list = database.query(DietaryLabel).offset(skip).limit(limit).all()
    # By default, return flat entities (for charts/widgets)
    # Use detailed=true to get entities with relationships
    if not detailed:
        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "data": dietarylabel_list
        }

    result = []
    for db_dietarylabel in dietarylabel_list:
        related_recipe_ids = database.query(dietarylabels.c["recipes"]).filter(dietarylabels.c["dietaryLabels"] == db_dietarylabel.id).all()
        item_data = {
            "dietarylabel": db_dietarylabel,
            "recipe_ids": [x[0] for x in related_recipe_ids],
        }
        result.append(item_data)
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": result
    }
@router.get("/dietarylabel/search/", response_model=None, tags=["DietaryLabel"])
def search_dietarylabel(
    description: str = None,
    name: str = None,
    database: Session = Depends(get_db)
) -> list:
    """Search DietaryLabel entities by attributes"""
    query = database.query(DietaryLabel)

    if description is not None:
        query = query.filter(DietaryLabel.description.ilike(f"%{description}%"))
    if name is not None:
        query = query.filter(DietaryLabel.name.ilike(f"%{name}%"))

    results = query.all()
    return results


@router.get("/dietarylabel/{dietarylabel_id}/", response_model=None, tags=["DietaryLabel"])
async def get_dietarylabel(dietarylabel_id: int, database: Session = Depends(get_db)) -> DietaryLabel:
    db_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == dietarylabel_id).first()
    if db_dietarylabel is None:
        raise HTTPException(status_code=404, detail="DietaryLabel not found")

    related_recipe_ids = database.query(dietarylabels.c["recipes"]).filter(dietarylabels.c["dietaryLabels"] == db_dietarylabel.id).all()
    response_data = {
        "dietarylabel": db_dietarylabel,
        "recipe_ids": [x[0] for x in related_recipe_ids],
}
    return response_data



@router.post("/dietarylabel/", response_model=None, tags=["DietaryLabel"])
async def create_dietarylabel(dietarylabel_data: DietaryLabelCreate, database: Session = Depends(get_db)) -> DietaryLabel:

    if dietarylabel_data.recipes:
        for id in dietarylabel_data.recipes:
            # Entity already validated before creation
            related_recipe = database.query(Recipe).filter(Recipe.id == id).first()
            if not related_recipe:
                raise HTTPException(status_code=404, detail=f"Recipe with ID {id} not found")

    db_dietarylabel = DietaryLabel(
        description=dietarylabel_data.description,        name=dietarylabel_data.name        )

    database.add(db_dietarylabel)
    database.flush()
    database.refresh(db_dietarylabel)



    if dietarylabel_data.recipes:
        for id in dietarylabel_data.recipes:
            # Entity already validated before creation
            related_recipe = database.query(Recipe).filter(Recipe.id == id).first()
            # Create the association
            association = dietarylabels.insert().values(dietaryLabels=db_dietarylabel.id, recipes=related_recipe.id)
            database.execute(association)
            database.flush()


    related_recipe_ids = database.query(dietarylabels.c["recipes"]).filter(dietarylabels.c["dietaryLabels"] == db_dietarylabel.id).all()
    response_data = {
        "dietarylabel": db_dietarylabel,
        "recipe_ids": [x[0] for x in related_recipe_ids],
    }
    database.commit()
    database.refresh(db_dietarylabel)
    return response_data


@router.post("/dietarylabel/bulk/", response_model=None, tags=["DietaryLabel"])
async def bulk_create_dietarylabel(items: list[DietaryLabelCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple DietaryLabel entities at once"""
    if any(getattr(item, field, None) for item in items for field in ['recipes']):
        raise HTTPException(status_code=422, detail="Bulk creation of DietaryLabel with relationships is not supported; use POST /dietarylabel/ to validate and persist its relationships")
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item

            db_dietarylabel = DietaryLabel(
                description=item_data.description,                name=item_data.name            )
            database.add(db_dietarylabel)
            database.flush()  # Get ID without committing
            created_items.append(db_dietarylabel.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of DietaryLabel failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} DietaryLabel entities"
    }


@router.delete("/dietarylabel/bulk/", response_model=None, tags=["DietaryLabel"])
async def bulk_delete_dietarylabel(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple DietaryLabel entities at once"""
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == item_id).first()
        if db_dietarylabel:
            conflict = dietarylabel_delete_conflict(db_dietarylabel)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete DietaryLabel " + str(item_id) + ": " + conflict)
            database.delete(db_dietarylabel)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} DietaryLabel entities"
    }

@router.put("/dietarylabel/{dietarylabel_id}/", response_model=None, tags=["DietaryLabel"])
async def update_dietarylabel(dietarylabel_id: int, dietarylabel_data: DietaryLabelCreate, database: Session = Depends(get_db)) -> DietaryLabel:
    db_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == dietarylabel_id).first()
    if db_dietarylabel is None:
        raise HTTPException(status_code=404, detail="DietaryLabel not found")

    setattr(db_dietarylabel, 'description', dietarylabel_data.description)
    setattr(db_dietarylabel, 'name', dietarylabel_data.name)
    if dietarylabel_data.recipes is not None:
        existing_related_recipe_ids = [assoc._mapping["recipes"] for assoc in database.execute(
            dietarylabels.select().where(dietarylabels.c["dietaryLabels"] == db_dietarylabel.id))]

        related_recipes_to_remove = set(existing_related_recipe_ids) - set(dietarylabel_data.recipes)
        for related_recipe_id in related_recipes_to_remove:
            association = dietarylabels.delete().where(
                (dietarylabels.c["dietaryLabels"] == db_dietarylabel.id) & (dietarylabels.c["recipes"] == related_recipe_id))
            database.execute(association)

        new_related_recipe_ids = set(dietarylabel_data.recipes) - set(existing_related_recipe_ids)
        for related_recipe_id in new_related_recipe_ids:
            related_recipe = database.query(Recipe).filter(Recipe.id == related_recipe_id).first()
            if related_recipe is None:
                raise HTTPException(status_code=404, detail="Recipe with ID " + str(related_recipe_id) + " not found")
            association = dietarylabels.insert().values(recipes=related_recipe.id, dietaryLabels=db_dietarylabel.id)
            database.execute(association)
    database.commit()
    database.refresh(db_dietarylabel)

    related_recipe_ids = database.query(dietarylabels.c["recipes"]).filter(dietarylabels.c["dietaryLabels"] == db_dietarylabel.id).all()
    response_data = {
        "dietarylabel": db_dietarylabel,
        "recipe_ids": [x[0] for x in related_recipe_ids],
    }
    return response_data


def dietarylabel_delete_conflict(db_dietarylabel, deleting=None, wholes=()):
    """Why this DietaryLabel cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_dietarylabel)
        deleting = [db_dietarylabel] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    return None


@router.delete("/dietarylabel/{dietarylabel_id}/", response_model=None, tags=["DietaryLabel"])
async def delete_dietarylabel(dietarylabel_id: int, database: Session = Depends(get_db)):
    db_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == dietarylabel_id).first()
    if db_dietarylabel is None:
        raise HTTPException(status_code=404, detail="DietaryLabel not found")
    conflict = dietarylabel_delete_conflict(db_dietarylabel)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete DietaryLabel " + str(dietarylabel_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_dietarylabel = {
        attr.key: getattr(db_dietarylabel, attr.key)
        for attr in db_dietarylabel.__mapper__.column_attrs
    }
    database.delete(db_dietarylabel)
    database.commit()
    return deleted_dietarylabel

@router.post("/dietarylabel/{dietarylabel_id}/recipes/{recipe_id}/", response_model=None, tags=["DietaryLabel Relationships"])
async def add_recipes_to_dietarylabel(dietarylabel_id: int, recipe_id: int, database: Session = Depends(get_db)):
    """Add a Recipe to this DietaryLabel's recipes relationship"""
    db_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == dietarylabel_id).first()
    if db_dietarylabel is None:
        raise HTTPException(status_code=404, detail="DietaryLabel not found")

    related_recipe = database.query(Recipe).filter(Recipe.id == recipe_id).first()
    if related_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")

    # Check if relationship already exists
    existing = database.query(dietarylabels).filter(
        (dietarylabels.c["dietaryLabels"] == dietarylabel_id) &
        (dietarylabels.c["recipes"] == recipe_id)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Relationship already exists")

    # Create the association
    association = dietarylabels.insert().values(dietaryLabels=dietarylabel_id, recipes=recipe_id)
    database.execute(association)
    database.commit()

    return {"message": "Recipe added to recipes successfully"}


@router.delete("/dietarylabel/{dietarylabel_id}/recipes/{recipe_id}/", response_model=None, tags=["DietaryLabel Relationships"])
async def remove_recipes_from_dietarylabel(dietarylabel_id: int, recipe_id: int, database: Session = Depends(get_db)):
    """Remove a Recipe from this DietaryLabel's recipes relationship"""
    db_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == dietarylabel_id).first()
    if db_dietarylabel is None:
        raise HTTPException(status_code=404, detail="DietaryLabel not found")

    # Check if relationship exists
    existing = database.query(dietarylabels).filter(
        (dietarylabels.c["dietaryLabels"] == dietarylabel_id) &
        (dietarylabels.c["recipes"] == recipe_id)
    ).first()

    if not existing:
        raise HTTPException(status_code=404, detail="Relationship not found")


    # Delete the association
    association = dietarylabels.delete().where(
        (dietarylabels.c["dietaryLabels"] == dietarylabel_id) &
        (dietarylabels.c["recipes"] == recipe_id)
    )
    database.execute(association)
    database.commit()

    return {"message": "Recipe removed from recipes successfully"}


@router.get("/dietarylabel/{dietarylabel_id}/recipes/", response_model=None, tags=["DietaryLabel Relationships"])
async def get_recipes_of_dietarylabel(dietarylabel_id: int, database: Session = Depends(get_db)):
    """Get all Recipe entities related to this DietaryLabel through recipes"""
    db_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == dietarylabel_id).first()
    if db_dietarylabel is None:
        raise HTTPException(status_code=404, detail="DietaryLabel not found")

    related_recipe_ids = database.query(dietarylabels.c["recipes"]).filter(dietarylabels.c["dietaryLabels"] == dietarylabel_id).all()
    related_recipe_list = database.query(Recipe).filter(Recipe.id.in_([id[0] for id in related_recipe_ids])).all()

    return {
        "dietarylabel_id": dietarylabel_id,
        "recipes_count": len(related_recipe_list),
        "recipes": related_recipe_list
    }



