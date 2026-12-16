# Class_Diagram API

Generated from the domain model, like `api_contract.json` (the same facts, machine-readable) and the
frontend's typed client `src/api/generated/client.ts`. Regenerating the backend rewrites this file.

- Base URL: `VITE_API_URL` (default `http://localhost:8000`). Paths end with `/` except `/health` and `/statistics`.
- A relation is WRITTEN by its end name holding ids (`project: 3`, `tags: [1, 2]`) and READ back as a
  foreign-key column (`project_id`) on the record that holds it; lists of related records come from the
  relation routes or `?detailed=true`.
- Errors: a route's own error is `{"error": str, "message": str | object, "detail": str | object}` (show `detail`);
  request validation (422) is `{"detail": [{"loc": [..., field], "msg": str, "type": str}]}`;
  an unexpected failure is a plain-text 500 `Internal Server Error`.

## DietaryLabel

- Primary key `id` (int); path parameter `dietarylabel_id` (int).
- Record (what reads return): `id` int, `createdAt` datetime, `description` str | null, `name` str, `updatedAt` datetime
- `DietaryLabelCreate` (POST and PUT body; PUT replaces every attribute and each to-one relation whose key the record holds, and keeps any other relation it leaves out): `description` (str, optional, nullable), `name` (str, required), `recipes` (int[], optional, nullable)
- `?detailed=true` adds: `recipes` Recipe[]

- `GET /dietarylabel/`; query `detailed` bool = false -> `DietaryLabel[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /dietarylabel/count/` -> `{"count": int}`
- `GET /dietarylabel/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": DietaryLabel[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /dietarylabel/search/`; query `description` str (substring match), `name` str (substring match) -> `DietaryLabel[]` (a JSON array)
- `GET /dietarylabel/{dietarylabel_id}/` -> `{"dietarylabel": DietaryLabel, "recipe_ids": int[]}` (the record is under `"dietarylabel"`)
- `POST /dietarylabel/`; body `DietaryLabelCreate` -> `{"dietarylabel": DietaryLabel, "recipe_ids": int[]}` (the record is under `"dietarylabel"`)
- `POST /dietarylabel/bulk/`; body `DietaryLabelCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /dietarylabel/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /dietarylabel/{dietarylabel_id}/`; body `DietaryLabelCreate` -> `{"dietarylabel": DietaryLabel, "recipe_ids": int[]}` (the record is under `"dietarylabel"`)
- `DELETE /dietarylabel/{dietarylabel_id}/` -> `DietaryLabel` record
- `POST /dietarylabel/{dietarylabel_id}/recipes/{recipe_id}/` -> `{"message": str}`
- `DELETE /dietarylabel/{dietarylabel_id}/recipes/{recipe_id}/` -> `{"message": str}`
- `GET /dietarylabel/{dietarylabel_id}/recipes/` -> `{"dietarylabel_id": id, "recipes_count": int, "recipes": Recipe[]}`

## Ingredient

- Primary key `id` (int); path parameter `ingredient_id` (int).
- Record (what reads return): `id` int, `alternateNames` str | null, `createdAt` datetime, `defaultUnit` str | null, `name` str, `updatedAt` datetime, `pantryItems_id` int
- `IngredientCreate` (POST and PUT body; PUT replaces every attribute and each to-one relation whose key the record holds, and keeps any other relation it leaves out): `alternateNames` (str, optional, nullable), `defaultUnit` (str, optional, nullable), `name` (str, required), `pantryItems` (int, required), `recipeIngredientEntries` (int[], optional, nullable)
- `?detailed=true` adds: `pantryItems` PantryItem | null, `recipeIngredientEntries` RecipeIngredient[]

- `GET /ingredient/`; query `detailed` bool = false -> `Ingredient[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /ingredient/count/` -> `{"count": int}`
- `GET /ingredient/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": Ingredient[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /ingredient/search/`; query `alternateNames` str (substring match), `defaultUnit` str (substring match), `name` str (substring match) -> `Ingredient[]` (a JSON array)
- `GET /ingredient/{ingredient_id}/` -> `{"ingredient": Ingredient, "recipeIngredientEntries_ids": int[]}` (the record is under `"ingredient"`)
- `POST /ingredient/`; body `IngredientCreate` -> `{"ingredient": Ingredient, "recipeIngredientEntries_ids": int[]}` (the record is under `"ingredient"`)
- `POST /ingredient/bulk/`; body `IngredientCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /ingredient/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /ingredient/{ingredient_id}/`; body `IngredientCreate` -> `{"ingredient": Ingredient, "recipeIngredientEntries_ids": int[]}` (the record is under `"ingredient"`)
- `DELETE /ingredient/{ingredient_id}/` -> `Ingredient` record
- `GET /ingredient/{ingredient_id}/recipeIngredientEntries/` -> `{"ingredient_id": id, "recipeIngredientEntries_count": int, "recipeIngredientEntries": RecipeIngredient[]}`

## MealPlan

- Primary key `id` (int); path parameter `mealplan_id` (int).
- Record (what reads return): `id` int, `weekStartDate` date
- `MealPlanCreate` (POST and PUT body; PUT replaces every attribute and each to-one relation whose key the record holds, and keeps any other relation it leaves out): `weekStartDate` (date, required), `plannedMeals` (int[], optional, nullable)
- `?detailed=true` adds: `plannedMeals` PlannedMeal[]

- `GET /mealplan/`; query `detailed` bool = false -> `MealPlan[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /mealplan/count/` -> `{"count": int}`
- `GET /mealplan/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": MealPlan[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /mealplan/{mealplan_id}/` -> `{"mealplan": MealPlan, "plannedMeals_ids": int[]}` (the record is under `"mealplan"`)
- `POST /mealplan/`; body `MealPlanCreate` -> `{"mealplan": MealPlan, "plannedMeals_ids": int[]}` (the record is under `"mealplan"`)
- `POST /mealplan/bulk/`; body `MealPlanCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /mealplan/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /mealplan/{mealplan_id}/`; body `MealPlanCreate` -> `{"mealplan": MealPlan, "plannedMeals_ids": int[]}` (the record is under `"mealplan"`)
- `DELETE /mealplan/{mealplan_id}/` -> `MealPlan` record
- `GET /mealplan/{mealplan_id}/plannedMeals/` -> `{"mealplan_id": id, "plannedMeals_count": int, "plannedMeals": PlannedMeal[]}`

## PantryItem

- Primary key `id` (int); path parameter `pantryitem_id` (int).
- Record (what reads return): `id` int, `expiryDate` date | null, `quantity` float, `unit` str
- `PantryItemCreate` (POST and PUT body; PUT replaces every attribute and each to-one relation whose key the record holds, and keeps any other relation it leaves out): `expiryDate` (date, optional, nullable), `quantity` (float, required), `unit` (str, required), `ingredient` (int[], optional, nullable)
- `?detailed=true` adds: `ingredient` Ingredient[]

- `GET /pantryitem/`; query `detailed` bool = false -> `PantryItem[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /pantryitem/count/` -> `{"count": int}`
- `GET /pantryitem/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": PantryItem[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /pantryitem/search/`; query `quantity` float, `unit` str (substring match) -> `PantryItem[]` (a JSON array)
- `GET /pantryitem/{pantryitem_id}/` -> `{"pantryitem": PantryItem, "ingredient_ids": int[]}` (the record is under `"pantryitem"`)
- `POST /pantryitem/`; body `PantryItemCreate` -> `{"pantryitem": PantryItem, "ingredient_ids": int[]}` (the record is under `"pantryitem"`)
- `POST /pantryitem/bulk/`; body `PantryItemCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /pantryitem/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /pantryitem/{pantryitem_id}/`; body `PantryItemCreate` -> `{"pantryitem": PantryItem, "ingredient_ids": int[]}` (the record is under `"pantryitem"`)
- `DELETE /pantryitem/{pantryitem_id}/` -> `PantryItem` record
- `GET /pantryitem/{pantryitem_id}/ingredient/` -> `{"pantryitem_id": id, "ingredient_count": int, "ingredient": Ingredient[]}`

## PlannedMeal

- Primary key `id` (int); path parameter `plannedmeal_id` (int).
- Record (what reads return): `id` int, `date` date, `mealPlan_id` int, `plannedMealRecipe_id` int
- `PlannedMealCreate` (POST and PUT body; PUT replaces every attribute and each to-one relation whose key the record holds, and keeps any other relation it leaves out): `date` (date, required), `mealPlan` (int, required), `plannedMealRecipe` (int, required)
- `?detailed=true` adds: `mealPlan` MealPlan | null, `plannedMealRecipe` Recipe | null

- `GET /plannedmeal/`; query `detailed` bool = false -> `PlannedMeal[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /plannedmeal/count/` -> `{"count": int}`
- `GET /plannedmeal/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": PlannedMeal[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /plannedmeal/{plannedmeal_id}/` -> `{"plannedmeal": PlannedMeal}` (the record is under `"plannedmeal"`)
- `POST /plannedmeal/`; body `PlannedMealCreate` -> `PlannedMeal` record
- `POST /plannedmeal/bulk/`; body `PlannedMealCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /plannedmeal/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /plannedmeal/{plannedmeal_id}/`; body `PlannedMealCreate` -> `PlannedMeal` record
- `DELETE /plannedmeal/{plannedmeal_id}/` -> `PlannedMeal` record

## Recipe

- Primary key `id` (int); path parameter `recipe_id` (int).
- Record (what reads return): `id` int, `instructions` str, `name` str, `preparationTime` int
- `RecipeCreate` (POST and PUT body; PUT replaces every attribute and each to-one relation whose key the record holds, and keeps any other relation it leaves out): `instructions` (str, required), `name` (str, required), `preparationTime` (int, required), `dietaryLabels` (int[], optional, nullable), `plannedMeals` (int[], optional, nullable), `recipeIngredients` (int[], optional, nullable)
- `?detailed=true` adds: `dietaryLabels` DietaryLabel[], `plannedMeals` PlannedMeal[], `recipeIngredients` RecipeIngredient[]

- `GET /recipe/`; query `detailed` bool = false -> `Recipe[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /recipe/count/` -> `{"count": int}`
- `GET /recipe/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": Recipe[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /recipe/search/`; query `instructions` str (substring match), `name` str (substring match), `preparationTime` int -> `Recipe[]` (a JSON array)
- `GET /recipe/{recipe_id}/` -> `{"recipe": Recipe, "dietarylabel_ids": int[], "plannedMeals_ids": int[], "recipeIngredients_ids": int[]}` (the record is under `"recipe"`)
- `POST /recipe/`; body `RecipeCreate` -> `{"recipe": Recipe, "dietarylabel_ids": int[], "plannedMeals_ids": int[], "recipeIngredients_ids": int[]}` (the record is under `"recipe"`)
- `POST /recipe/bulk/`; body `RecipeCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /recipe/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /recipe/{recipe_id}/`; body `RecipeCreate` -> `{"recipe": Recipe, "dietarylabel_ids": int[], "plannedMeals_ids": int[], "recipeIngredients_ids": int[]}` (the record is under `"recipe"`)
- `DELETE /recipe/{recipe_id}/` -> `Recipe` record
- `POST /recipe/{recipe_id}/dietaryLabels/{dietarylabel_id}/` -> `{"message": str}`
- `DELETE /recipe/{recipe_id}/dietaryLabels/{dietarylabel_id}/` -> `{"message": str}`
- `GET /recipe/{recipe_id}/dietaryLabels/` -> `{"recipe_id": id, "dietaryLabels_count": int, "dietaryLabels": DietaryLabel[]}`
- `GET /recipe/{recipe_id}/plannedMeals/` -> `{"recipe_id": id, "plannedMeals_count": int, "plannedMeals": PlannedMeal[]}`
- `GET /recipe/{recipe_id}/recipeIngredients/` -> `{"recipe_id": id, "recipeIngredients_count": int, "recipeIngredients": RecipeIngredient[]}`

## RecipeIngredient

- Primary key `id` (int); path parameter `recipeingredient_id` (int).
- Record (what reads return): `id` int, `createdAt` datetime, `quantity` float, `unit` str, `updatedAt` datetime, `ingredient_id` int, `recipe_id` int
- `RecipeIngredientCreate` (POST and PUT body; PUT replaces every attribute and each to-one relation whose key the record holds, and keeps any other relation it leaves out): `quantity` (float, required), `unit` (str, required), `ingredient` (int, required), `recipe` (int, required)
- `?detailed=true` adds: `ingredient` Ingredient | null, `recipe` Recipe | null

- `GET /recipeingredient/`; query `detailed` bool = false -> `RecipeIngredient[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /recipeingredient/count/` -> `{"count": int}`
- `GET /recipeingredient/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": RecipeIngredient[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /recipeingredient/search/`; query `quantity` float, `unit` str (substring match) -> `RecipeIngredient[]` (a JSON array)
- `GET /recipeingredient/{recipeingredient_id}/` -> `{"recipeingredient": RecipeIngredient}` (the record is under `"recipeingredient"`)
- `POST /recipeingredient/`; body `RecipeIngredientCreate` -> `RecipeIngredient` record
- `POST /recipeingredient/bulk/`; body `RecipeIngredientCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /recipeingredient/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /recipeingredient/{recipeingredient_id}/`; body `RecipeIngredientCreate` -> `RecipeIngredient` record
- `DELETE /recipeingredient/{recipeingredient_id}/` -> `RecipeIngredient` record

## System

- `GET /` -> `{"name": str, "version": str, "status": str}`
- `GET /health` -> `{"status": str, "timestamp": str, "database": str}`
- `GET /statistics` -> `{"<class>_count": int, ..., "total_entities": int}`
