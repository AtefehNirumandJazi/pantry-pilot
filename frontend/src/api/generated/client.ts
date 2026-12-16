// The typed client of the backend API, generated from the domain model "Class_Diagram".
// The backend generated with every HTTP method (as the web app generator does) serves exactly these
// routes; its api_contract.json and API.md describe them. Regenerating rewrites this file: put your
// own calls elsewhere.
//
// Every function returns the plain value: a record, an array of records, a count. The
// backend's wrappers (`{"task": ..., "tag_ids": [...]}`, `{"tags_count": ..., "tags": [...]}`,
// `{"params": {...}}`) never reach the caller. Every failure is thrown as one ApiError.
// Requests go through axios, so the app's axios defaults and interceptors apply to them.
//
// The names this file fixes start with "api"/"Api"/"API" and never end in "Api"; the objects
// generated per class end in "Api" (`taskApi`), so no class name can collide with them.
import axios from "axios";
import type * as T from "./types";

/** The backend's address (VITE_API_URL, without a trailing slash): the one place it is defined. */
export const API_BASE_URL: string = String(import.meta.env.VITE_API_URL || "http://localhost:8000").replace(/\/+$/, "");

/** GET /<class>/paginated/. */
export interface ApiPage<Item> {
  total: number;
  skip: number;
  limit: number;
  data: Item[];
}

/** POST /<class>/bulk/. */
export interface ApiBulkCreateResult<Id> {
  created_count: number;
  created_ids: Id[];
  message: string;
}

/** DELETE /<class>/bulk/. */
export interface ApiBulkDeleteResult<Id> {
  deleted_count: number;
  not_found: Id[];
  message: string;
}

/** What a method route returns: its result and anything it printed. */
export interface ApiMethodResult<Result> {
  result: Result;
  output: string | null;
}

/**
 * A failed request. `status` is the HTTP status (0 when the backend was not reached),
 * `message` what to show the user, `fields` the message per invalid body field (422),
 * `body` the response body as the backend sent it.
 */
export class ApiError extends Error {
  status: number;
  fields: Record<string, string>;
  body: unknown;

  constructor(status: number, message: string, fields: Record<string, string> = {}, body: unknown = null) {
    super(message);
    Object.setPrototypeOf(this, ApiError.prototype);
    this.name = "ApiError";
    this.status = status;
    this.fields = fields;
    this.body = body;
  }
}

const apiDescribe = (value: unknown): string => (typeof value === "string" ? value : JSON.stringify(value));

/** Every error body the backend sends: {error, message, detail}, FastAPI's 422 {detail: [...]}, plain text. */
const apiErrorFromResponse = (status: number, body: unknown): ApiError => {
  const data = (body && typeof body === "object" ? body : {}) as Record<string, any>;
  const detail = data.detail;
  if (Array.isArray(detail)) {
    const fields: Record<string, string> = {};
    const parts = detail.map((item: any) => {
      const field = Array.isArray(item?.loc) && item.loc.length ? String(item.loc[item.loc.length - 1]) : "field";
      fields[field] = String(item?.msg ?? "invalid");
      return `${field}: ${fields[field]}`;
    });
    return new ApiError(status, parts.join("; "), fields, body);
  }
  if (detail !== undefined && detail !== null && detail !== "") {
    const message = typeof detail === "object" && typeof detail.message === "string" ? detail.message : apiDescribe(detail);
    return new ApiError(status, message, {}, body);
  }
  if (typeof data.message === "string" && data.message) return new ApiError(status, data.message, {}, body);
  if (typeof body === "string" && body) return new ApiError(status, body, {}, body);
  return new ApiError(status, `Request failed with status ${status}`, {}, body);
};

/** A path joined to API_BASE_URL (an http(s) URL is kept as it is), with its query parameters. */
export const apiUrl = (path: string, query?: object): string => {
  const joined = /^https?:\/\//i.test(path) ? path : API_BASE_URL + (path.startsWith("/") ? path : `/${path}`);
  const params = Object.entries(query || {})
    .filter(([, value]) => value !== undefined && value !== null && value !== "")
    .map(([key, value]) => `${encodeURIComponent(key)}=${encodeURIComponent(String(value))}`);
  if (!params.length) return joined;
  return joined + (joined.includes("?") ? "&" : "?") + params.join("&");
};

/** One request to the backend: the response body, or an ApiError. */
export async function apiRequest<R>(method: string, path: string, options: { query?: object; body?: unknown } = {}): Promise<R> {
  try {
    const response = await axios.request<R>({ method, url: apiUrl(path, options.query), data: options.body });
    return response.data;
  } catch (err) {
    if (!axios.isAxiosError(err)) throw err;
    if (err.response) throw apiErrorFromResponse(err.response.status, err.response.data);
    throw new ApiError(0, "Network error. Please try again.", {}, err);
  }
}

const apiSegment = (value: string | number): string => encodeURIComponent(String(value));

/** The DietaryLabel routes (/dietarylabel/). */
export const dietaryLabelApi = {
  /** GET /dietarylabel/ */
  list: (): Promise<T.DietaryLabel[]> => apiRequest<T.DietaryLabel[]>("GET", "/dietarylabel/"),
  /** GET /dietarylabel/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.DietaryLabelDetailed[]> =>
    apiRequest<T.DietaryLabelDetailed[]>("GET", "/dietarylabel/", { query: { detailed: true } }),
  /** GET /dietarylabel/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/dietarylabel/count/")).count,
  /** GET /dietarylabel/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.DietaryLabel>> =>
    apiRequest<ApiPage<T.DietaryLabel>>("GET", "/dietarylabel/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /dietarylabel/search/ */
  search: (filters: T.DietaryLabelSearch): Promise<T.DietaryLabel[]> =>
    apiRequest<T.DietaryLabel[]>("GET", "/dietarylabel/search/", { query: filters }),
  /** GET /dietarylabel/{dietarylabel_id}/ */
  get: async (dietarylabel_id: number): Promise<T.DietaryLabel> =>
    (await apiRequest<{ dietarylabel: T.DietaryLabel }>("GET", `/dietarylabel/${apiSegment(dietarylabel_id)}/`)).dietarylabel,
  /** POST /dietarylabel/ */
  create: async (body: T.DietaryLabelCreate): Promise<T.DietaryLabel> =>
    (await apiRequest<{ dietarylabel: T.DietaryLabel }>("POST", `/dietarylabel/`, { body })).dietarylabel,
  /** POST /dietarylabel/bulk/ */
  bulkCreate: (items: T.DietaryLabelCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/dietarylabel/bulk/", { body: items }),
  /** PUT /dietarylabel/{dietarylabel_id}/: replaces every attribute and each to-one relation whose key the record holds,
      keeps any other relation left out. */
  update: async (dietarylabel_id: number, body: T.DietaryLabelCreate): Promise<T.DietaryLabel> =>
    (await apiRequest<{ dietarylabel: T.DietaryLabel }>("PUT", `/dietarylabel/${apiSegment(dietarylabel_id)}/`, { body })).dietarylabel,
  /** DELETE /dietarylabel/{dietarylabel_id}/: returns the deleted record. */
  delete: (dietarylabel_id: number): Promise<T.DietaryLabel> =>
    apiRequest<T.DietaryLabel>("DELETE", `/dietarylabel/${apiSegment(dietarylabel_id)}/`),
  /** DELETE /dietarylabel/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/dietarylabel/bulk/", { body: ids }),
  relations: {
    recipes: {
      /** GET /dietarylabel/{dietarylabel_id}/recipes/: the related Recipe records. */
      list: async (dietarylabel_id: number): Promise<T.Recipe[]> =>
        (await apiRequest<{ recipes: T.Recipe[] }>("GET", `/dietarylabel/${apiSegment(dietarylabel_id)}/recipes/`)).recipes,
      /** POST /dietarylabel/{dietarylabel_id}/recipes/{recipe_id}/ */
      add: async (dietarylabel_id: number, recipe_id: number): Promise<void> => {
        await apiRequest("POST", `/dietarylabel/${apiSegment(dietarylabel_id)}/recipes/${apiSegment(recipe_id)}/`);
      },
      /** DELETE /dietarylabel/{dietarylabel_id}/recipes/{recipe_id}/ */
      remove: async (dietarylabel_id: number, recipe_id: number): Promise<void> => {
        await apiRequest("DELETE", `/dietarylabel/${apiSegment(dietarylabel_id)}/recipes/${apiSegment(recipe_id)}/`);
      },
    },
  },
};

/** The Ingredient routes (/ingredient/). */
export const ingredientApi = {
  /** GET /ingredient/ */
  list: (): Promise<T.Ingredient[]> => apiRequest<T.Ingredient[]>("GET", "/ingredient/"),
  /** GET /ingredient/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.IngredientDetailed[]> =>
    apiRequest<T.IngredientDetailed[]>("GET", "/ingredient/", { query: { detailed: true } }),
  /** GET /ingredient/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/ingredient/count/")).count,
  /** GET /ingredient/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.Ingredient>> =>
    apiRequest<ApiPage<T.Ingredient>>("GET", "/ingredient/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /ingredient/search/ */
  search: (filters: T.IngredientSearch): Promise<T.Ingredient[]> =>
    apiRequest<T.Ingredient[]>("GET", "/ingredient/search/", { query: filters }),
  /** GET /ingredient/{ingredient_id}/ */
  get: async (ingredient_id: number): Promise<T.Ingredient> =>
    (await apiRequest<{ ingredient: T.Ingredient }>("GET", `/ingredient/${apiSegment(ingredient_id)}/`)).ingredient,
  /** POST /ingredient/ */
  create: async (body: T.IngredientCreate): Promise<T.Ingredient> =>
    (await apiRequest<{ ingredient: T.Ingredient }>("POST", `/ingredient/`, { body })).ingredient,
  /** POST /ingredient/bulk/ */
  bulkCreate: (items: T.IngredientCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/ingredient/bulk/", { body: items }),
  /** PUT /ingredient/{ingredient_id}/: replaces every attribute and each to-one relation whose key the record holds,
      keeps any other relation left out. */
  update: async (ingredient_id: number, body: T.IngredientCreate): Promise<T.Ingredient> =>
    (await apiRequest<{ ingredient: T.Ingredient }>("PUT", `/ingredient/${apiSegment(ingredient_id)}/`, { body })).ingredient,
  /** DELETE /ingredient/{ingredient_id}/: returns the deleted record. */
  delete: (ingredient_id: number): Promise<T.Ingredient> =>
    apiRequest<T.Ingredient>("DELETE", `/ingredient/${apiSegment(ingredient_id)}/`),
  /** DELETE /ingredient/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/ingredient/bulk/", { body: ids }),
  relations: {
    recipeIngredientEntries: {
      /** GET /ingredient/{ingredient_id}/recipeIngredientEntries/: the related RecipeIngredient records. */
      list: async (ingredient_id: number): Promise<T.RecipeIngredient[]> =>
        (await apiRequest<{ recipeIngredientEntries: T.RecipeIngredient[] }>("GET", `/ingredient/${apiSegment(ingredient_id)}/recipeIngredientEntries/`)).recipeIngredientEntries,
    },
  },
};

/** The MealPlan routes (/mealplan/). */
export const mealPlanApi = {
  /** GET /mealplan/ */
  list: (): Promise<T.MealPlan[]> => apiRequest<T.MealPlan[]>("GET", "/mealplan/"),
  /** GET /mealplan/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.MealPlanDetailed[]> =>
    apiRequest<T.MealPlanDetailed[]>("GET", "/mealplan/", { query: { detailed: true } }),
  /** GET /mealplan/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/mealplan/count/")).count,
  /** GET /mealplan/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.MealPlan>> =>
    apiRequest<ApiPage<T.MealPlan>>("GET", "/mealplan/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /mealplan/{mealplan_id}/ */
  get: async (mealplan_id: number): Promise<T.MealPlan> =>
    (await apiRequest<{ mealplan: T.MealPlan }>("GET", `/mealplan/${apiSegment(mealplan_id)}/`)).mealplan,
  /** POST /mealplan/ */
  create: async (body: T.MealPlanCreate): Promise<T.MealPlan> =>
    (await apiRequest<{ mealplan: T.MealPlan }>("POST", `/mealplan/`, { body })).mealplan,
  /** POST /mealplan/bulk/ */
  bulkCreate: (items: T.MealPlanCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/mealplan/bulk/", { body: items }),
  /** PUT /mealplan/{mealplan_id}/: replaces every attribute and each to-one relation whose key the record holds,
      keeps any other relation left out. */
  update: async (mealplan_id: number, body: T.MealPlanCreate): Promise<T.MealPlan> =>
    (await apiRequest<{ mealplan: T.MealPlan }>("PUT", `/mealplan/${apiSegment(mealplan_id)}/`, { body })).mealplan,
  /** DELETE /mealplan/{mealplan_id}/: returns the deleted record. */
  delete: (mealplan_id: number): Promise<T.MealPlan> =>
    apiRequest<T.MealPlan>("DELETE", `/mealplan/${apiSegment(mealplan_id)}/`),
  /** DELETE /mealplan/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/mealplan/bulk/", { body: ids }),
  relations: {
    plannedMeals: {
      /** GET /mealplan/{mealplan_id}/plannedMeals/: the related PlannedMeal records. */
      list: async (mealplan_id: number): Promise<T.PlannedMeal[]> =>
        (await apiRequest<{ plannedMeals: T.PlannedMeal[] }>("GET", `/mealplan/${apiSegment(mealplan_id)}/plannedMeals/`)).plannedMeals,
    },
  },
};

/** The PantryItem routes (/pantryitem/). */
export const pantryItemApi = {
  /** GET /pantryitem/ */
  list: (): Promise<T.PantryItem[]> => apiRequest<T.PantryItem[]>("GET", "/pantryitem/"),
  /** GET /pantryitem/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.PantryItemDetailed[]> =>
    apiRequest<T.PantryItemDetailed[]>("GET", "/pantryitem/", { query: { detailed: true } }),
  /** GET /pantryitem/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/pantryitem/count/")).count,
  /** GET /pantryitem/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.PantryItem>> =>
    apiRequest<ApiPage<T.PantryItem>>("GET", "/pantryitem/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /pantryitem/search/ */
  search: (filters: T.PantryItemSearch): Promise<T.PantryItem[]> =>
    apiRequest<T.PantryItem[]>("GET", "/pantryitem/search/", { query: filters }),
  /** GET /pantryitem/{pantryitem_id}/ */
  get: async (pantryitem_id: number): Promise<T.PantryItem> =>
    (await apiRequest<{ pantryitem: T.PantryItem }>("GET", `/pantryitem/${apiSegment(pantryitem_id)}/`)).pantryitem,
  /** POST /pantryitem/ */
  create: async (body: T.PantryItemCreate): Promise<T.PantryItem> =>
    (await apiRequest<{ pantryitem: T.PantryItem }>("POST", `/pantryitem/`, { body })).pantryitem,
  /** POST /pantryitem/bulk/ */
  bulkCreate: (items: T.PantryItemCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/pantryitem/bulk/", { body: items }),
  /** PUT /pantryitem/{pantryitem_id}/: replaces every attribute and each to-one relation whose key the record holds,
      keeps any other relation left out. */
  update: async (pantryitem_id: number, body: T.PantryItemCreate): Promise<T.PantryItem> =>
    (await apiRequest<{ pantryitem: T.PantryItem }>("PUT", `/pantryitem/${apiSegment(pantryitem_id)}/`, { body })).pantryitem,
  /** DELETE /pantryitem/{pantryitem_id}/: returns the deleted record. */
  delete: (pantryitem_id: number): Promise<T.PantryItem> =>
    apiRequest<T.PantryItem>("DELETE", `/pantryitem/${apiSegment(pantryitem_id)}/`),
  /** DELETE /pantryitem/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/pantryitem/bulk/", { body: ids }),
  relations: {
    ingredient: {
      /** GET /pantryitem/{pantryitem_id}/ingredient/: the related Ingredient records. */
      list: async (pantryitem_id: number): Promise<T.Ingredient[]> =>
        (await apiRequest<{ ingredient: T.Ingredient[] }>("GET", `/pantryitem/${apiSegment(pantryitem_id)}/ingredient/`)).ingredient,
    },
  },
};

/** The PlannedMeal routes (/plannedmeal/). */
export const plannedMealApi = {
  /** GET /plannedmeal/ */
  list: (): Promise<T.PlannedMeal[]> => apiRequest<T.PlannedMeal[]>("GET", "/plannedmeal/"),
  /** GET /plannedmeal/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.PlannedMealDetailed[]> =>
    apiRequest<T.PlannedMealDetailed[]>("GET", "/plannedmeal/", { query: { detailed: true } }),
  /** GET /plannedmeal/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/plannedmeal/count/")).count,
  /** GET /plannedmeal/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.PlannedMeal>> =>
    apiRequest<ApiPage<T.PlannedMeal>>("GET", "/plannedmeal/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /plannedmeal/{plannedmeal_id}/ */
  get: async (plannedmeal_id: number): Promise<T.PlannedMeal> =>
    (await apiRequest<{ plannedmeal: T.PlannedMeal }>("GET", `/plannedmeal/${apiSegment(plannedmeal_id)}/`)).plannedmeal,
  /** POST /plannedmeal/ */
  create: async (body: T.PlannedMealCreate): Promise<T.PlannedMeal> =>
    apiRequest<T.PlannedMeal>("POST", `/plannedmeal/`, { body }),
  /** POST /plannedmeal/bulk/ */
  bulkCreate: (items: T.PlannedMealCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/plannedmeal/bulk/", { body: items }),
  /** PUT /plannedmeal/{plannedmeal_id}/: replaces every attribute and each to-one relation whose key the record holds,
      keeps any other relation left out. */
  update: async (plannedmeal_id: number, body: T.PlannedMealCreate): Promise<T.PlannedMeal> =>
    apiRequest<T.PlannedMeal>("PUT", `/plannedmeal/${apiSegment(plannedmeal_id)}/`, { body }),
  /** DELETE /plannedmeal/{plannedmeal_id}/: returns the deleted record. */
  delete: (plannedmeal_id: number): Promise<T.PlannedMeal> =>
    apiRequest<T.PlannedMeal>("DELETE", `/plannedmeal/${apiSegment(plannedmeal_id)}/`),
  /** DELETE /plannedmeal/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/plannedmeal/bulk/", { body: ids }),
};

/** The Recipe routes (/recipe/). */
export const recipeApi = {
  /** GET /recipe/ */
  list: (): Promise<T.Recipe[]> => apiRequest<T.Recipe[]>("GET", "/recipe/"),
  /** GET /recipe/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.RecipeDetailed[]> =>
    apiRequest<T.RecipeDetailed[]>("GET", "/recipe/", { query: { detailed: true } }),
  /** GET /recipe/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/recipe/count/")).count,
  /** GET /recipe/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.Recipe>> =>
    apiRequest<ApiPage<T.Recipe>>("GET", "/recipe/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /recipe/search/ */
  search: (filters: T.RecipeSearch): Promise<T.Recipe[]> =>
    apiRequest<T.Recipe[]>("GET", "/recipe/search/", { query: filters }),
  /** GET /recipe/{recipe_id}/ */
  get: async (recipe_id: number): Promise<T.Recipe> =>
    (await apiRequest<{ recipe: T.Recipe }>("GET", `/recipe/${apiSegment(recipe_id)}/`)).recipe,
  /** POST /recipe/ */
  create: async (body: T.RecipeCreate): Promise<T.Recipe> =>
    (await apiRequest<{ recipe: T.Recipe }>("POST", `/recipe/`, { body })).recipe,
  /** POST /recipe/bulk/ */
  bulkCreate: (items: T.RecipeCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/recipe/bulk/", { body: items }),
  /** PUT /recipe/{recipe_id}/: replaces every attribute and each to-one relation whose key the record holds,
      keeps any other relation left out. */
  update: async (recipe_id: number, body: T.RecipeCreate): Promise<T.Recipe> =>
    (await apiRequest<{ recipe: T.Recipe }>("PUT", `/recipe/${apiSegment(recipe_id)}/`, { body })).recipe,
  /** DELETE /recipe/{recipe_id}/: returns the deleted record. */
  delete: (recipe_id: number): Promise<T.Recipe> =>
    apiRequest<T.Recipe>("DELETE", `/recipe/${apiSegment(recipe_id)}/`),
  /** DELETE /recipe/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/recipe/bulk/", { body: ids }),
  relations: {
    dietaryLabels: {
      /** GET /recipe/{recipe_id}/dietaryLabels/: the related DietaryLabel records. */
      list: async (recipe_id: number): Promise<T.DietaryLabel[]> =>
        (await apiRequest<{ dietaryLabels: T.DietaryLabel[] }>("GET", `/recipe/${apiSegment(recipe_id)}/dietaryLabels/`)).dietaryLabels,
      /** POST /recipe/{recipe_id}/dietaryLabels/{dietarylabel_id}/ */
      add: async (recipe_id: number, dietarylabel_id: number): Promise<void> => {
        await apiRequest("POST", `/recipe/${apiSegment(recipe_id)}/dietaryLabels/${apiSegment(dietarylabel_id)}/`);
      },
      /** DELETE /recipe/{recipe_id}/dietaryLabels/{dietarylabel_id}/ */
      remove: async (recipe_id: number, dietarylabel_id: number): Promise<void> => {
        await apiRequest("DELETE", `/recipe/${apiSegment(recipe_id)}/dietaryLabels/${apiSegment(dietarylabel_id)}/`);
      },
    },
    plannedMeals: {
      /** GET /recipe/{recipe_id}/plannedMeals/: the related PlannedMeal records. */
      list: async (recipe_id: number): Promise<T.PlannedMeal[]> =>
        (await apiRequest<{ plannedMeals: T.PlannedMeal[] }>("GET", `/recipe/${apiSegment(recipe_id)}/plannedMeals/`)).plannedMeals,
    },
    recipeIngredients: {
      /** GET /recipe/{recipe_id}/recipeIngredients/: the related RecipeIngredient records. */
      list: async (recipe_id: number): Promise<T.RecipeIngredient[]> =>
        (await apiRequest<{ recipeIngredients: T.RecipeIngredient[] }>("GET", `/recipe/${apiSegment(recipe_id)}/recipeIngredients/`)).recipeIngredients,
    },
  },
};

/** The RecipeIngredient routes (/recipeingredient/). */
export const recipeIngredientApi = {
  /** GET /recipeingredient/ */
  list: (): Promise<T.RecipeIngredient[]> => apiRequest<T.RecipeIngredient[]>("GET", "/recipeingredient/"),
  /** GET /recipeingredient/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.RecipeIngredientDetailed[]> =>
    apiRequest<T.RecipeIngredientDetailed[]>("GET", "/recipeingredient/", { query: { detailed: true } }),
  /** GET /recipeingredient/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/recipeingredient/count/")).count,
  /** GET /recipeingredient/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.RecipeIngredient>> =>
    apiRequest<ApiPage<T.RecipeIngredient>>("GET", "/recipeingredient/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /recipeingredient/search/ */
  search: (filters: T.RecipeIngredientSearch): Promise<T.RecipeIngredient[]> =>
    apiRequest<T.RecipeIngredient[]>("GET", "/recipeingredient/search/", { query: filters }),
  /** GET /recipeingredient/{recipeingredient_id}/ */
  get: async (recipeingredient_id: number): Promise<T.RecipeIngredient> =>
    (await apiRequest<{ recipeingredient: T.RecipeIngredient }>("GET", `/recipeingredient/${apiSegment(recipeingredient_id)}/`)).recipeingredient,
  /** POST /recipeingredient/ */
  create: async (body: T.RecipeIngredientCreate): Promise<T.RecipeIngredient> =>
    apiRequest<T.RecipeIngredient>("POST", `/recipeingredient/`, { body }),
  /** POST /recipeingredient/bulk/ */
  bulkCreate: (items: T.RecipeIngredientCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/recipeingredient/bulk/", { body: items }),
  /** PUT /recipeingredient/{recipeingredient_id}/: replaces every attribute and each to-one relation whose key the record holds,
      keeps any other relation left out. */
  update: async (recipeingredient_id: number, body: T.RecipeIngredientCreate): Promise<T.RecipeIngredient> =>
    apiRequest<T.RecipeIngredient>("PUT", `/recipeingredient/${apiSegment(recipeingredient_id)}/`, { body }),
  /** DELETE /recipeingredient/{recipeingredient_id}/: returns the deleted record. */
  delete: (recipeingredient_id: number): Promise<T.RecipeIngredient> =>
    apiRequest<T.RecipeIngredient>("DELETE", `/recipeingredient/${apiSegment(recipeingredient_id)}/`),
  /** DELETE /recipeingredient/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/recipeingredient/bulk/", { body: ids }),
};

/** The routes every generated backend has. */
export const apiSystem = {
  /** GET / */
  root: (): Promise<{ name: string; version: string; status: string }> => apiRequest("GET", "/"),
  /** GET /health */
  health: (): Promise<{ status: string; timestamp: string; database: string }> => apiRequest("GET", "/health"),
  /** GET /statistics: `<class>_count` per class and `total_entities`. */
  statistics: (): Promise<Record<string, number>> => apiRequest("GET", "/statistics"),
};