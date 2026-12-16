import enum
import os
# Both spellings are bound on purpose. Generated code uses the trailing-
# underscore aliases so a modelled class named List, Optional or DateTime
# cannot shadow them. The PLAIN names are imported too because this file is
# routinely edited afterwards by an LLM, which writes ordinary Python and has
# no reason to know about the aliasing convention; without the plain names
# such edits fail to import:
#
#     Mapped_[Optional[int]]        undefined name 'Optional'
#     mapped_column(DateTime())     undefined name 'DateTime'
#
# so every aliased name below is bound both ways.
from typing import List, Optional, List as List_, Optional as Optional_
from sqlalchemy import (
    create_engine, Enum, UniqueConstraint as _UniqueConstraint, event as _sa_event,
    Boolean, Column, Date, DateTime, Float, ForeignKey, Integer, Interval,
    PickleType, String, Table, Text, Time,
    Column as Column_, ForeignKey as ForeignKey_, Table as Table_,
    Text as Text_, Boolean as Boolean_, String as String_, Date as Date_,
    Time as Time_, DateTime as DateTime_, Float as Float_, Integer as Integer_,
    Interval as Interval_, PickleType as PickleType_,
)
from sqlalchemy.orm import (
    column_property, DeclarativeBase, Mapped, Mapped as Mapped_, mapped_column,
    relationship
)
from datetime import datetime as dt_datetime, time as dt_time, date as dt_date, timedelta as dt_timedelta
from uuid import uuid4 as _uuid4


def _new_str_id() -> str:
    """Server-side surrogate for string primary keys named ``id``.

    A string PK has no autoincrement; without a default every INSERT dies
    on NOT NULL (the id is in nobody's hands: create schemas rightly
    exclude the server-owned ``id``, so the server must mint it).
    """
    return _uuid4().hex


def _configure_sqlite_engine(engine):
    """Enforce declared foreign keys on every SQLite connection."""
    if engine.dialect.name == "sqlite":
        @_sa_event.listens_for(engine, "connect")
        def _enable_foreign_keys(connection, _record):
            previous_autocommit = getattr(connection, "autocommit", None)
            if previous_autocommit is not None:
                connection.autocommit = True
            cursor = connection.cursor()
            try:
                cursor.execute("PRAGMA foreign_keys=ON")
            finally:
                cursor.close()
                if previous_autocommit is not None:
                    connection.autocommit = previous_autocommit


class Base(DeclarativeBase):
    pass



# Tables definition for many-to-many relationships
dietarylabels = Table_(
    "dietarylabels",
    Base.metadata,
    Column_("dietaryLabels", ForeignKey_("dietarylabel.id"), primary_key=True),
    Column_("recipes", ForeignKey_("recipe.id"), primary_key=True),
)

# Tables definition
class RecipeIngredient(Base):
    __tablename__ = "recipeingredient"
    id: Mapped_[int] = mapped_column(primary_key=True)
    quantity: Mapped_[float] = mapped_column(Float_)
    unit: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    createdAt: Mapped_[dt_datetime] = mapped_column(DateTime_, default=dt_datetime.now)
    updatedAt: Mapped_[dt_datetime] = mapped_column(DateTime_, default=dt_datetime.now, onupdate=dt_datetime.now)
    ingredient_id: Mapped_[int] = mapped_column(ForeignKey_("ingredient.id"))
    recipe_id: Mapped_[int] = mapped_column(ForeignKey_("recipe.id"))

class Recipe(Base):
    __tablename__ = "recipe"
    id: Mapped_[int] = mapped_column(primary_key=True)
    name: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    instructions: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    preparationTime: Mapped_[int] = mapped_column(Integer_)

class PlannedMeal(Base):
    __tablename__ = "plannedmeal"
    id: Mapped_[int] = mapped_column(primary_key=True)
    date: Mapped_[dt_date] = mapped_column(Date_)
    mealPlan_id: Mapped_[int] = mapped_column(ForeignKey_("mealplan.id"))
    plannedMealRecipe_id: Mapped_[int] = mapped_column(ForeignKey_("recipe.id"))

class PantryItem(Base):
    __tablename__ = "pantryitem"
    id: Mapped_[int] = mapped_column(primary_key=True)
    quantity: Mapped_[float] = mapped_column(Float_)
    unit: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    expiryDate: Mapped_[Optional_[dt_date]] = mapped_column(Date_, nullable=True)

class MealPlan(Base):
    __tablename__ = "mealplan"
    id: Mapped_[int] = mapped_column(primary_key=True)
    weekStartDate: Mapped_[dt_date] = mapped_column(Date_)

class Ingredient(Base):
    __tablename__ = "ingredient"
    id: Mapped_[int] = mapped_column(primary_key=True)
    name: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    defaultUnit: Mapped_[Optional_[str]] = mapped_column(Text_().with_variant(String_(4000), "oracle"), nullable=True)
    alternateNames: Mapped_[Optional_[str]] = mapped_column(Text_().with_variant(String_(4000), "oracle"), nullable=True)
    createdAt: Mapped_[dt_datetime] = mapped_column(DateTime_, default=dt_datetime.now)
    updatedAt: Mapped_[dt_datetime] = mapped_column(DateTime_, default=dt_datetime.now, onupdate=dt_datetime.now)
    pantryItems_id: Mapped_[int] = mapped_column(ForeignKey_("pantryitem.id"))

class DietaryLabel(Base):
    __tablename__ = "dietarylabel"
    id: Mapped_[int] = mapped_column(primary_key=True)
    name: Mapped_[str] = mapped_column(Text_().with_variant(String_(4000), "oracle"))
    description: Mapped_[Optional_[str]] = mapped_column(Text_().with_variant(String_(4000), "oracle"), nullable=True)
    createdAt: Mapped_[dt_datetime] = mapped_column(DateTime_, default=dt_datetime.now)
    updatedAt: Mapped_[dt_datetime] = mapped_column(DateTime_, default=dt_datetime.now, onupdate=dt_datetime.now)


#--- Relationships of the recipeingredient table

RecipeIngredient.ingredient: Mapped_["Ingredient"] = relationship("Ingredient", back_populates="recipeIngredientEntries", uselist=False, foreign_keys=[RecipeIngredient.ingredient_id])

RecipeIngredient.recipe: Mapped_["Recipe"] = relationship("Recipe", back_populates="recipeIngredients", uselist=False, foreign_keys=[RecipeIngredient.recipe_id])

#--- Relationships of the recipe table
Recipe.dietaryLabels: Mapped_[List_["DietaryLabel"]] = relationship("DietaryLabel", secondary=dietarylabels, back_populates="recipes")
Recipe.plannedMeals: Mapped_[List_["PlannedMeal"]] = relationship("PlannedMeal", back_populates="plannedMealRecipe", foreign_keys=[PlannedMeal.plannedMealRecipe_id])
Recipe.recipeIngredients: Mapped_[List_["RecipeIngredient"]] = relationship("RecipeIngredient", back_populates="recipe", foreign_keys=[RecipeIngredient.recipe_id], cascade="all, delete-orphan")

#--- Relationships of the plannedmeal table

PlannedMeal.mealPlan: Mapped_["MealPlan"] = relationship("MealPlan", back_populates="plannedMeals", uselist=False, foreign_keys=[PlannedMeal.mealPlan_id])

PlannedMeal.plannedMealRecipe: Mapped_["Recipe"] = relationship("Recipe", back_populates="plannedMeals", uselist=False, foreign_keys=[PlannedMeal.plannedMealRecipe_id])

#--- Relationships of the pantryitem table
PantryItem.ingredient: Mapped_[List_["Ingredient"]] = relationship("Ingredient", back_populates="pantryItems", foreign_keys=[Ingredient.pantryItems_id])

#--- Relationships of the mealplan table
MealPlan.plannedMeals: Mapped_[List_["PlannedMeal"]] = relationship("PlannedMeal", back_populates="mealPlan", foreign_keys=[PlannedMeal.mealPlan_id], cascade="all, delete-orphan")

#--- Relationships of the ingredient table

Ingredient.pantryItems: Mapped_["PantryItem"] = relationship("PantryItem", back_populates="ingredient", uselist=False, foreign_keys=[Ingredient.pantryItems_id])
Ingredient.recipeIngredientEntries: Mapped_[List_["RecipeIngredient"]] = relationship("RecipeIngredient", back_populates="ingredient", foreign_keys=[RecipeIngredient.ingredient_id])

#--- Relationships of the dietarylabel table
DietaryLabel.recipes: Mapped_[List_["Recipe"]] = relationship("Recipe", secondary=dietarylabels, back_populates="dietaryLabels")

# Database connection (override the default with the DATABASE_URL environment variable)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/Class_Diagram.db")  # SQLite connection
engine = create_engine(DATABASE_URL)
_configure_sqlite_engine(engine)

if __name__ == "__main__":
    # Create tables in the database only when this module is executed directly,
    # so importing it never touches the database as a side effect.
    if DATABASE_URL.startswith("sqlite"):
        os.makedirs("data", exist_ok=True)  # folder for the default SQLite database
    Base.metadata.create_all(engine, checkfirst=True)