// The records and request bodies of the backend API, generated from the domain model
// "Class_Diagram" with the backend (its api_contract.json and API.md say the same).
// Regenerating rewrites this file: put your own types elsewhere.
//
// A relation is written and read under different keys: a create/update body WRITES the
// association end with ids (`<Class>Create`), a record READ back carries the foreign-key
// column `<end>_id` of the side that holds it (`<Class>`). A name this file derives that is
// already a class or enumeration of the model gets a number (`TaskCreate2`).

/** DietaryLabel as every read returns it. */
export interface DietaryLabel {
  id: number;
  createdAt: string;
  description: string | null;
  name: string;
  updatedAt: string;
}

/** The body that creates or updates DietaryLabel. PUT replaces every attribute and each to-one relation whose
    key the record holds, and keeps any other relation it leaves out. */
export interface DietaryLabelCreate {
  description?: string | null;
  name: string;
  recipes?: number[] | null;
}

/** DietaryLabel with its related records (GET /dietarylabel/?detailed=true). */
export interface DietaryLabelDetailed extends DietaryLabel {
  recipes: Recipe[];
}

/** Filters of GET /dietarylabel/search/: text matches a substring, any other value exactly. */
export interface DietaryLabelSearch {
  description?: string;
  name?: string;
}

/** Ingredient as every read returns it. */
export interface Ingredient {
  id: number;
  alternateNames: string | null;
  createdAt: string;
  defaultUnit: string | null;
  name: string;
  updatedAt: string;
  pantryItems_id: number;
}

/** The body that creates or updates Ingredient. PUT replaces every attribute and each to-one relation whose
    key the record holds, and keeps any other relation it leaves out. */
export interface IngredientCreate {
  alternateNames?: string | null;
  defaultUnit?: string | null;
  name: string;
  pantryItems: number;
  recipeIngredientEntries?: number[] | null;
}

/** Ingredient with its related records (GET /ingredient/?detailed=true). */
export interface IngredientDetailed extends Ingredient {
  pantryItems: PantryItem | null;
  recipeIngredientEntries: RecipeIngredient[];
}

/** Filters of GET /ingredient/search/: text matches a substring, any other value exactly. */
export interface IngredientSearch {
  alternateNames?: string;
  defaultUnit?: string;
  name?: string;
}

/** MealPlan as every read returns it. */
export interface MealPlan {
  id: number;
  weekStartDate: string;
}

/** The body that creates or updates MealPlan. PUT replaces every attribute and each to-one relation whose
    key the record holds, and keeps any other relation it leaves out. */
export interface MealPlanCreate {
  weekStartDate: string;
  plannedMeals?: number[] | null;
}

/** MealPlan with its related records (GET /mealplan/?detailed=true). */
export interface MealPlanDetailed extends MealPlan {
  plannedMeals: PlannedMeal[];
}

/** PantryItem as every read returns it. */
export interface PantryItem {
  id: number;
  expiryDate: string | null;
  quantity: number;
  unit: string;
}

/** The body that creates or updates PantryItem. PUT replaces every attribute and each to-one relation whose
    key the record holds, and keeps any other relation it leaves out. */
export interface PantryItemCreate {
  expiryDate?: string | null;
  quantity: number;
  unit: string;
  ingredient?: number[] | null;
}

/** PantryItem with its related records (GET /pantryitem/?detailed=true). */
export interface PantryItemDetailed extends PantryItem {
  ingredient: Ingredient[];
}

/** Filters of GET /pantryitem/search/: text matches a substring, any other value exactly. */
export interface PantryItemSearch {
  quantity?: number;
  unit?: string;
}

/** PlannedMeal as every read returns it. */
export interface PlannedMeal {
  id: number;
  date: string;
  mealPlan_id: number;
  plannedMealRecipe_id: number;
}

/** The body that creates or updates PlannedMeal. PUT replaces every attribute and each to-one relation whose
    key the record holds, and keeps any other relation it leaves out. */
export interface PlannedMealCreate {
  date: string;
  mealPlan: number;
  plannedMealRecipe: number;
}

/** PlannedMeal with its related records (GET /plannedmeal/?detailed=true). */
export interface PlannedMealDetailed extends PlannedMeal {
  mealPlan: MealPlan | null;
  plannedMealRecipe: Recipe | null;
}

/** Recipe as every read returns it. */
export interface Recipe {
  id: number;
  instructions: string;
  name: string;
  preparationTime: number;
}

/** The body that creates or updates Recipe. PUT replaces every attribute and each to-one relation whose
    key the record holds, and keeps any other relation it leaves out. */
export interface RecipeCreate {
  instructions: string;
  name: string;
  preparationTime: number;
  dietaryLabels?: number[] | null;
  plannedMeals?: number[] | null;
  recipeIngredients?: number[] | null;
}

/** Recipe with its related records (GET /recipe/?detailed=true). */
export interface RecipeDetailed extends Recipe {
  dietaryLabels: DietaryLabel[];
  plannedMeals: PlannedMeal[];
  recipeIngredients: RecipeIngredient[];
}

/** Filters of GET /recipe/search/: text matches a substring, any other value exactly. */
export interface RecipeSearch {
  instructions?: string;
  name?: string;
  preparationTime?: number;
}

/** RecipeIngredient as every read returns it. */
export interface RecipeIngredient {
  id: number;
  createdAt: string;
  quantity: number;
  unit: string;
  updatedAt: string;
  ingredient_id: number;
  recipe_id: number;
}

/** The body that creates or updates RecipeIngredient. PUT replaces every attribute and each to-one relation whose
    key the record holds, and keeps any other relation it leaves out. */
export interface RecipeIngredientCreate {
  quantity: number;
  unit: string;
  ingredient: number;
  recipe: number;
}

/** RecipeIngredient with its related records (GET /recipeingredient/?detailed=true). */
export interface RecipeIngredientDetailed extends RecipeIngredient {
  ingredient: Ingredient | null;
  recipe: Recipe | null;
}

/** Filters of GET /recipeingredient/search/: text matches a substring, any other value exactly. */
export interface RecipeIngredientSearch {
  quantity?: number;
  unit?: string;
}
