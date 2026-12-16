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


@router.get("/recipe/", response_model=None, tags=["Recipe"])
def get_all_recipe(detailed: bool = False, database: Session = Depends(get_db)) -> list:
    # Use detailed=true to get entities with eagerly loaded relationships (for tables with lookup columns)
    if detailed:
        # Eagerly load all relationships to avoid N+1 queries
        query = database.query(Recipe)
        recipe_list = query.all()

        # Serialize with relationships included
        result = []
        for db_recipe in recipe_list:
            item_dict = db_recipe.__dict__.copy()
            item_dict.pop('_sa_instance_state', None)

            # Add many-to-one relationships (foreign keys for lookup columns)

            # Add many-to-many and one-to-many relationship objects (full details)
            related_dietarylabel_list = database.query(DietaryLabel).join(dietarylabels, DietaryLabel.id == dietarylabels.c["dietaryLabels"]).filter(dietarylabels.c["recipes"] == db_recipe.id).all()
            item_dict['dietaryLabels'] = []
            for related_dietarylabel_obj in related_dietarylabel_list:
                related_dietarylabel_dict = related_dietarylabel_obj.__dict__.copy()
                related_dietarylabel_dict.pop('_sa_instance_state', None)
                item_dict['dietaryLabels'].append(related_dietarylabel_dict)
            related_plannedmeal_list = database.query(PlannedMeal).filter(PlannedMeal.plannedMealRecipe_id == db_recipe.id).all()
            item_dict['plannedMeals'] = []
            for related_plannedmeal_obj in related_plannedmeal_list:
                related_plannedmeal_dict = related_plannedmeal_obj.__dict__.copy()
                related_plannedmeal_dict.pop('_sa_instance_state', None)
                item_dict['plannedMeals'].append(related_plannedmeal_dict)
            related_recipeingredient_list = database.query(RecipeIngredient).filter(RecipeIngredient.recipe_id == db_recipe.id).all()
            item_dict['recipeIngredients'] = []
            for related_recipeingredient_obj in related_recipeingredient_list:
                related_recipeingredient_dict = related_recipeingredient_obj.__dict__.copy()
                related_recipeingredient_dict.pop('_sa_instance_state', None)
                item_dict['recipeIngredients'].append(related_recipeingredient_dict)

            result.append(item_dict)
        return result
    else:
        # Default: return flat entities (faster for charts/widgets without lookup columns)
        return database.query(Recipe).all()


@router.get("/recipe/count/", response_model=None, tags=["Recipe"])
def get_count_recipe(database: Session = Depends(get_db)) -> dict:
    """Get the total count of Recipe entities"""
    count = database.query(Recipe).count()
    return {"count": count}


@router.get("/recipe/paginated/", response_model=None, tags=["Recipe"])
def get_paginated_recipe(skip: int = 0, limit: int = 100, detailed: bool = False, database: Session = Depends(get_db)) -> dict:
    """Get paginated list of Recipe entities"""
    total = database.query(Recipe).count()
    recipe_list = database.query(Recipe).offset(skip).limit(limit).all()
    # By default, return flat entities (for charts/widgets)
    # Use detailed=true to get entities with relationships
    if not detailed:
        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "data": recipe_list
        }

    result = []
    for db_recipe in recipe_list:
        related_dietarylabel_ids = database.query(dietarylabels.c["dietaryLabels"]).filter(dietarylabels.c["recipes"] == db_recipe.id).all()
        plannedMeals_ids = database.query(PlannedMeal.id).filter(PlannedMeal.plannedMealRecipe_id == db_recipe.id).all()
        recipeIngredients_ids = database.query(RecipeIngredient.id).filter(RecipeIngredient.recipe_id == db_recipe.id).all()
        item_data = {
            "recipe": db_recipe,
            "dietarylabel_ids": [x[0] for x in related_dietarylabel_ids],
            "plannedMeals_ids": [x[0] for x in plannedMeals_ids],            "recipeIngredients_ids": [x[0] for x in recipeIngredients_ids]        }
        result.append(item_data)
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": result
    }
@router.get("/recipe/search/", response_model=None, tags=["Recipe"])
def search_recipe(
    instructions: str = None,
    name: str = None,
    preparationTime: int = None,
    database: Session = Depends(get_db)
) -> list:
    """Search Recipe entities by attributes"""
    query = database.query(Recipe)

    if instructions is not None:
        query = query.filter(Recipe.instructions.ilike(f"%{instructions}%"))
    if name is not None:
        query = query.filter(Recipe.name.ilike(f"%{name}%"))
    if preparationTime is not None:
        query = query.filter(Recipe.preparationTime == preparationTime)

    results = query.all()
    return results


@router.get("/recipe/{recipe_id}/", response_model=None, tags=["Recipe"])
async def get_recipe(recipe_id: int, database: Session = Depends(get_db)) -> Recipe:
    db_recipe = database.query(Recipe).filter(Recipe.id == recipe_id).first()
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")

    related_dietarylabel_ids = database.query(dietarylabels.c["dietaryLabels"]).filter(dietarylabels.c["recipes"] == db_recipe.id).all()
    plannedMeals_ids = database.query(PlannedMeal.id).filter(PlannedMeal.plannedMealRecipe_id == db_recipe.id).all()
    recipeIngredients_ids = database.query(RecipeIngredient.id).filter(RecipeIngredient.recipe_id == db_recipe.id).all()
    response_data = {
        "recipe": db_recipe,
        "dietarylabel_ids": [x[0] for x in related_dietarylabel_ids],
        "plannedMeals_ids": [x[0] for x in plannedMeals_ids],        "recipeIngredients_ids": [x[0] for x in recipeIngredients_ids]}
    return response_data



@router.post("/recipe/", response_model=None, tags=["Recipe"])
async def create_recipe(recipe_data: RecipeCreate, database: Session = Depends(get_db)) -> Recipe:

    if recipe_data.dietaryLabels:
        for id in recipe_data.dietaryLabels:
            # Entity already validated before creation
            related_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == id).first()
            if not related_dietarylabel:
                raise HTTPException(status_code=404, detail=f"DietaryLabel with ID {id} not found")

    db_recipe = Recipe(
        instructions=recipe_data.instructions,        name=recipe_data.name,        preparationTime=recipe_data.preparationTime        )

    database.add(db_recipe)
    database.flush()
    database.refresh(db_recipe)

    if recipe_data.plannedMeals:
        # Validate that all PlannedMeal IDs exist
        for related_plannedmeal_id in recipe_data.plannedMeals:
            related_plannedmeal = database.query(PlannedMeal).filter(PlannedMeal.id == related_plannedmeal_id).first()
            if not related_plannedmeal:
                raise HTTPException(status_code=400, detail=f"PlannedMeal with id {related_plannedmeal_id} not found")

        # Update the related entities with the new foreign key
        database.query(PlannedMeal).filter(PlannedMeal.id.in_(recipe_data.plannedMeals)).update(
            {PlannedMeal.plannedMealRecipe_id: db_recipe.id}, synchronize_session=False
        )
        database.flush()
    if recipe_data.recipeIngredients:
        # Validate that all RecipeIngredient IDs exist
        for related_recipeingredient_id in recipe_data.recipeIngredients:
            related_recipeingredient = database.query(RecipeIngredient).filter(RecipeIngredient.id == related_recipeingredient_id).first()
            if not related_recipeingredient:
                raise HTTPException(status_code=400, detail=f"RecipeIngredient with id {related_recipeingredient_id} not found")

        # Update the related entities with the new foreign key
        database.query(RecipeIngredient).filter(RecipeIngredient.id.in_(recipe_data.recipeIngredients)).update(
            {RecipeIngredient.recipe_id: db_recipe.id}, synchronize_session=False
        )
        database.flush()


    if recipe_data.dietaryLabels:
        for id in recipe_data.dietaryLabels:
            # Entity already validated before creation
            related_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == id).first()
            # Create the association
            association = dietarylabels.insert().values(recipes=db_recipe.id, dietaryLabels=related_dietarylabel.id)
            database.execute(association)
            database.flush()


    related_dietarylabel_ids = database.query(dietarylabels.c["dietaryLabels"]).filter(dietarylabels.c["recipes"] == db_recipe.id).all()
    plannedMeals_ids = database.query(PlannedMeal.id).filter(PlannedMeal.plannedMealRecipe_id == db_recipe.id).all()
    recipeIngredients_ids = database.query(RecipeIngredient.id).filter(RecipeIngredient.recipe_id == db_recipe.id).all()
    response_data = {
        "recipe": db_recipe,
        "dietarylabel_ids": [x[0] for x in related_dietarylabel_ids],
        "plannedMeals_ids": [x[0] for x in plannedMeals_ids],        "recipeIngredients_ids": [x[0] for x in recipeIngredients_ids]    }
    database.commit()
    database.refresh(db_recipe)
    return response_data


@router.post("/recipe/bulk/", response_model=None, tags=["Recipe"])
async def bulk_create_recipe(items: list[RecipeCreate], database: Session = Depends(get_db)) -> dict:
    """Create multiple Recipe entities at once"""
    if any(getattr(item, field, None) for item in items for field in ['dietaryLabels', 'plannedMeals', 'recipeIngredients']):
        raise HTTPException(status_code=422, detail="Bulk creation of Recipe with relationships is not supported; use POST /recipe/ to validate and persist its relationships")
    created_items = []
    errors = []

    for idx, item_data in enumerate(items):
        try:
            # Basic validation for each item

            db_recipe = Recipe(
                instructions=item_data.instructions,                name=item_data.name,                preparationTime=item_data.preparationTime            )
            database.add(db_recipe)
            database.flush()  # Get ID without committing
            created_items.append(db_recipe.id)
        except ValueError as e:
            errors.append({"index": idx, "error": str(e)})
        except IntegrityError as e:
            # The driver's text goes to the log; a failed flush ends the session's work.
            logger.error("Bulk creation of Recipe failed at item %s: %s", idx, e)
            errors.append({"index": idx, "error": integrity_error_detail(e)})
            break

    if errors:
        database.rollback()
        raise HTTPException(status_code=400, detail={"message": "Bulk creation failed", "errors": errors})

    database.commit()
    return {
        "created_count": len(created_items),
        "created_ids": created_items,
        "message": f"Successfully created {len(created_items)} Recipe entities"
    }


@router.delete("/recipe/bulk/", response_model=None, tags=["Recipe"])
async def bulk_delete_recipe(ids: list[int], database: Session = Depends(get_db)) -> dict:
    """Delete multiple Recipe entities at once"""
    # Aggregate deletion must account for every related lower bound. Until it
    # shares that validation, use the guarded individual delete endpoint.
    if ids:
        raise HTTPException(status_code=409, detail="Bulk deletion of Recipe can violate required relationships and is not supported; use the individual DELETE /recipe/ endpoint")
    deleted_count = 0
    not_found = []

    for item_id in ids:
        db_recipe = database.query(Recipe).filter(Recipe.id == item_id).first()
        if db_recipe:
            conflict = recipe_delete_conflict(db_recipe)
            if conflict:
                raise HTTPException(status_code=409, detail="Cannot delete Recipe " + str(item_id) + ": " + conflict)
            database.delete(db_recipe)
            deleted_count += 1
        else:
            not_found.append(item_id)

    database.commit()

    return {
        "deleted_count": deleted_count,
        "not_found": not_found,
        "message": f"Successfully deleted {deleted_count} Recipe entities"
    }

@router.put("/recipe/{recipe_id}/", response_model=None, tags=["Recipe"])
async def update_recipe(recipe_id: int, recipe_data: RecipeCreate, database: Session = Depends(get_db)) -> Recipe:
    db_recipe = database.query(Recipe).filter(Recipe.id == recipe_id).first()
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")

    setattr(db_recipe, 'instructions', recipe_data.instructions)
    setattr(db_recipe, 'name', recipe_data.name)
    setattr(db_recipe, 'preparationTime', recipe_data.preparationTime)
    if recipe_data.plannedMeals is not None:
        requested_plannedMeals = set(recipe_data.plannedMeals)
        current_plannedMeals = {
            getattr(item, 'id')
            for item in database.query(PlannedMeal).filter(PlannedMeal.plannedMealRecipe_id == db_recipe.id).all()
        }
        plannedMeals_to_detach = current_plannedMeals - requested_plannedMeals
        if plannedMeals_to_detach:
            raise HTTPException(status_code=409, detail="PlannedMeal " + ", ".join(str(item) for item in sorted(plannedMeals_to_detach)) + " requires a plannedMealRecipe: reassign it instead of removing it")
        plannedMeals_to_attach = requested_plannedMeals - current_plannedMeals
        for related_plannedmeal_id in plannedMeals_to_attach:
            related_plannedmeal = database.query(PlannedMeal).filter(PlannedMeal.id == related_plannedmeal_id).first()
            if not related_plannedmeal:
                raise HTTPException(status_code=400, detail="PlannedMeal with id " + str(related_plannedmeal_id) + " not found")
        if plannedMeals_to_attach:
            database.query(PlannedMeal).filter(PlannedMeal.id.in_(plannedMeals_to_attach)).update(
                {PlannedMeal.plannedMealRecipe_id: db_recipe.id}, synchronize_session=False
            )
    if recipe_data.recipeIngredients is not None:
        requested_recipeIngredients = set(recipe_data.recipeIngredients)
        current_recipeIngredients = {
            getattr(item, 'id')
            for item in database.query(RecipeIngredient).filter(RecipeIngredient.recipe_id == db_recipe.id).all()
        }
        recipeIngredients_to_detach = current_recipeIngredients - requested_recipeIngredients
        if recipeIngredients_to_detach:
            raise HTTPException(status_code=409, detail="RecipeIngredient " + ", ".join(str(item) for item in sorted(recipeIngredients_to_detach)) + " requires a recipe: reassign it instead of removing it")
        recipeIngredients_to_attach = requested_recipeIngredients - current_recipeIngredients
        for related_recipeingredient_id in recipeIngredients_to_attach:
            related_recipeingredient = database.query(RecipeIngredient).filter(RecipeIngredient.id == related_recipeingredient_id).first()
            if not related_recipeingredient:
                raise HTTPException(status_code=400, detail="RecipeIngredient with id " + str(related_recipeingredient_id) + " not found")
        if recipeIngredients_to_attach:
            database.query(RecipeIngredient).filter(RecipeIngredient.id.in_(recipeIngredients_to_attach)).update(
                {RecipeIngredient.recipe_id: db_recipe.id}, synchronize_session=False
            )
    if recipe_data.dietaryLabels is not None:
        existing_related_dietarylabel_ids = [assoc._mapping["dietaryLabels"] for assoc in database.execute(
            dietarylabels.select().where(dietarylabels.c["recipes"] == db_recipe.id))]

        related_dietarylabels_to_remove = set(existing_related_dietarylabel_ids) - set(recipe_data.dietaryLabels)
        for related_dietarylabel_id in related_dietarylabels_to_remove:
            association = dietarylabels.delete().where(
                (dietarylabels.c["recipes"] == db_recipe.id) & (dietarylabels.c["dietaryLabels"] == related_dietarylabel_id))
            database.execute(association)

        new_related_dietarylabel_ids = set(recipe_data.dietaryLabels) - set(existing_related_dietarylabel_ids)
        for related_dietarylabel_id in new_related_dietarylabel_ids:
            related_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == related_dietarylabel_id).first()
            if related_dietarylabel is None:
                raise HTTPException(status_code=404, detail="DietaryLabel with ID " + str(related_dietarylabel_id) + " not found")
            association = dietarylabels.insert().values(dietaryLabels=related_dietarylabel.id, recipes=db_recipe.id)
            database.execute(association)
    database.commit()
    database.refresh(db_recipe)

    related_dietarylabel_ids = database.query(dietarylabels.c["dietaryLabels"]).filter(dietarylabels.c["recipes"] == db_recipe.id).all()
    plannedMeals_ids = database.query(PlannedMeal.id).filter(PlannedMeal.plannedMealRecipe_id == db_recipe.id).all()
    recipeIngredients_ids = database.query(RecipeIngredient.id).filter(RecipeIngredient.recipe_id == db_recipe.id).all()
    response_data = {
        "recipe": db_recipe,
        "dietarylabel_ids": [x[0] for x in related_dietarylabel_ids],
        "plannedMeals_ids": [x[0] for x in plannedMeals_ids],        "recipeIngredients_ids": [x[0] for x in recipeIngredients_ids]    }
    return response_data


def recipe_delete_conflict(db_recipe, deleting=None, wholes=()):
    """Why this Recipe cannot be deleted (None when it can): a related record
    would be left without a link it requires. Covers the parts deleted with it;
    ``deleting`` holds every record of the delete, since none of them can block it,
    and ``wholes`` the records on the way down to this part."""
    if deleting is None:
        state = sa_inspect(db_recipe)
        deleting = [db_recipe] + [item[0] for item in state.mapper.cascade_iterator("delete", state)]
    related_plannedMeals = db_recipe.plannedMeals
    for related in (list(related_plannedMeals) if isinstance(related_plannedMeals, list) else [item for item in [related_plannedMeals] if item is not None]):
        remaining = 0
        if related not in deleting and remaining < 1:
            return "PlannedMeal " + str(getattr(related, 'id')) + " requires at least 1 plannedMealRecipe"
    if any(whole is db_recipe for whole in wholes):
        return "Recipe " + str(getattr(db_recipe, 'id')) + " is one of its own parts"
    from routers.recipeingredient import recipeingredient_delete_conflict
    parts_recipeIngredients = db_recipe.recipeIngredients
    for part in (list(parts_recipeIngredients) if isinstance(parts_recipeIngredients, list) else [item for item in [parts_recipeIngredients] if item is not None]):
        conflict = recipeingredient_delete_conflict(part, deleting, wholes + (db_recipe,))
        if conflict:
            return "RecipeIngredient " + str(getattr(part, 'id')) + " would be deleted with it, and " + conflict
    return None


@router.delete("/recipe/{recipe_id}/", response_model=None, tags=["Recipe"])
async def delete_recipe(recipe_id: int, database: Session = Depends(get_db)):
    db_recipe = database.query(Recipe).filter(Recipe.id == recipe_id).first()
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    conflict = recipe_delete_conflict(db_recipe)
    if conflict:
        raise HTTPException(status_code=409, detail="Cannot delete Recipe " + str(recipe_id) + ": " + conflict)
    # Snapshot the columns before deleting: cascading the association-class
    # links loads relationship collections whose back-references would make
    # the JSON encoder recurse endlessly on the live object.
    deleted_recipe = {
        attr.key: getattr(db_recipe, attr.key)
        for attr in db_recipe.__mapper__.column_attrs
    }
    database.delete(db_recipe)
    database.commit()
    return deleted_recipe

@router.post("/recipe/{recipe_id}/dietaryLabels/{dietarylabel_id}/", response_model=None, tags=["Recipe Relationships"])
async def add_dietaryLabels_to_recipe(recipe_id: int, dietarylabel_id: int, database: Session = Depends(get_db)):
    """Add a DietaryLabel to this Recipe's dietaryLabels relationship"""
    db_recipe = database.query(Recipe).filter(Recipe.id == recipe_id).first()
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")

    related_dietarylabel = database.query(DietaryLabel).filter(DietaryLabel.id == dietarylabel_id).first()
    if related_dietarylabel is None:
        raise HTTPException(status_code=404, detail="DietaryLabel not found")

    # Check if relationship already exists
    existing = database.query(dietarylabels).filter(
        (dietarylabels.c["recipes"] == recipe_id) &
        (dietarylabels.c["dietaryLabels"] == dietarylabel_id)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Relationship already exists")

    # Create the association
    association = dietarylabels.insert().values(recipes=recipe_id, dietaryLabels=dietarylabel_id)
    database.execute(association)
    database.commit()

    return {"message": "DietaryLabel added to dietaryLabels successfully"}


@router.delete("/recipe/{recipe_id}/dietaryLabels/{dietarylabel_id}/", response_model=None, tags=["Recipe Relationships"])
async def remove_dietaryLabels_from_recipe(recipe_id: int, dietarylabel_id: int, database: Session = Depends(get_db)):
    """Remove a DietaryLabel from this Recipe's dietaryLabels relationship"""
    db_recipe = database.query(Recipe).filter(Recipe.id == recipe_id).first()
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")

    # Check if relationship exists
    existing = database.query(dietarylabels).filter(
        (dietarylabels.c["recipes"] == recipe_id) &
        (dietarylabels.c["dietaryLabels"] == dietarylabel_id)
    ).first()

    if not existing:
        raise HTTPException(status_code=404, detail="Relationship not found")


    # Delete the association
    association = dietarylabels.delete().where(
        (dietarylabels.c["recipes"] == recipe_id) &
        (dietarylabels.c["dietaryLabels"] == dietarylabel_id)
    )
    database.execute(association)
    database.commit()

    return {"message": "DietaryLabel removed from dietaryLabels successfully"}


@router.get("/recipe/{recipe_id}/dietaryLabels/", response_model=None, tags=["Recipe Relationships"])
async def get_dietaryLabels_of_recipe(recipe_id: int, database: Session = Depends(get_db)):
    """Get all DietaryLabel entities related to this Recipe through dietaryLabels"""
    db_recipe = database.query(Recipe).filter(Recipe.id == recipe_id).first()
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")

    related_dietarylabel_ids = database.query(dietarylabels.c["dietaryLabels"]).filter(dietarylabels.c["recipes"] == recipe_id).all()
    related_dietarylabel_list = database.query(DietaryLabel).filter(DietaryLabel.id.in_([id[0] for id in related_dietarylabel_ids])).all()

    return {
        "recipe_id": recipe_id,
        "dietaryLabels_count": len(related_dietarylabel_list),
        "dietaryLabels": related_dietarylabel_list
    }


@router.get("/recipe/{recipe_id}/plannedMeals/", response_model=None, tags=["Recipe Relationships"])
async def get_plannedMeals_of_recipe(recipe_id: int, database: Session = Depends(get_db)):
    """Get all PlannedMeal entities related to this Recipe through plannedMeals"""
    db_recipe = database.query(Recipe).filter(Recipe.id == recipe_id).first()
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")

    plannedMeals_list = database.query(PlannedMeal).filter(PlannedMeal.plannedMealRecipe_id == recipe_id).all()

    return {
        "recipe_id": recipe_id,
        "plannedMeals_count": len(plannedMeals_list),
        "plannedMeals": plannedMeals_list
    }

@router.get("/recipe/{recipe_id}/recipeIngredients/", response_model=None, tags=["Recipe Relationships"])
async def get_recipeIngredients_of_recipe(recipe_id: int, database: Session = Depends(get_db)):
    """Get all RecipeIngredient entities related to this Recipe through recipeIngredients"""
    db_recipe = database.query(Recipe).filter(Recipe.id == recipe_id).first()
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")

    recipeIngredients_list = database.query(RecipeIngredient).filter(RecipeIngredient.recipe_id == recipe_id).all()

    return {
        "recipe_id": recipe_id,
        "recipeIngredients_count": len(recipeIngredients_list),
        "recipeIngredients": recipeIngredients_list
    }


