from datetime import datetime, date, time
from typing import Any, List, Optional, Union, Set
from enum import Enum
from pydantic import BaseModel, field_validator


############################################
# Enumerations are defined here
############################################

############################################
# Classes are defined here
############################################
class RecipeIngredientCreate(BaseModel):
    quantity: float
    unit: str
    ingredient: int  # N:1 Relationship (mandatory)
    recipe: int  # N:1 Relationship (mandatory)

    @field_validator('unit')
    @classmethod
    def validate_RecipeIngredient_text_not_blank(cls, v):
        """A required text attribute must not be empty or only whitespace."""
        if not v.strip():
            raise ValueError("must not be empty")
        return v


class RecipeCreate(BaseModel):
    instructions: str
    name: str
    preparationTime: int
    dietaryLabels: Optional[List[int]] = None  # N:M Relationship (optional)
    plannedMeals: Optional[List[int]] = None  # 1:N Relationship
    recipeIngredients: Optional[List[int]] = None  # 1:N Relationship

    @field_validator('instructions', 'name')
    @classmethod
    def validate_Recipe_text_not_blank(cls, v):
        """A required text attribute must not be empty or only whitespace."""
        if not v.strip():
            raise ValueError("must not be empty")
        return v


class PlannedMealCreate(BaseModel):
    date: date
    mealPlan: int  # N:1 Relationship (mandatory)
    plannedMealRecipe: int  # N:1 Relationship (mandatory)


class PantryItemCreate(BaseModel):
    expiryDate: Optional[date] = None
    quantity: float
    unit: str
    ingredient: Optional[List[int]] = None  # 1:N Relationship

    @field_validator('unit')
    @classmethod
    def validate_PantryItem_text_not_blank(cls, v):
        """A required text attribute must not be empty or only whitespace."""
        if not v.strip():
            raise ValueError("must not be empty")
        return v


class MealPlanCreate(BaseModel):
    weekStartDate: date
    plannedMeals: Optional[List[int]] = None  # 1:N Relationship


class IngredientCreate(BaseModel):
    alternateNames: Optional[str] = None
    defaultUnit: Optional[str] = None
    name: str
    recipeIngredientEntries: Optional[List[int]] = None  # 1:N Relationship
    pantryItems: int  # N:1 Relationship (mandatory)

    @field_validator('name')
    @classmethod
    def validate_Ingredient_text_not_blank(cls, v):
        """A required text attribute must not be empty or only whitespace."""
        if not v.strip():
            raise ValueError("must not be empty")
        return v


class DietaryLabelCreate(BaseModel):
    description: Optional[str] = None
    name: str
    recipes: Optional[List[int]] = None  # N:M Relationship (optional)

    @field_validator('name')
    @classmethod
    def validate_DietaryLabel_text_not_blank(cls, v):
        """A required text attribute must not be empty or only whitespace."""
        if not v.strip():
            raise ValueError("must not be empty")
        return v


