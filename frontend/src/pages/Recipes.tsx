import React from "react";
import { useNavigate } from "react-router-dom";
import { PageExtras } from "../extensions.runtime";
import { TableBlock } from "../components/runtime/TableBlock";
import { CrudButton } from "../components/runtime/CrudButton";

const Recipes: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-recipes" style={{
            "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
            "minHeight": "100vh",
            "background": "#f8fafc",
            "color": "#0f172a"
          }}>
    <nav id="container_nav_4" className="assistant-nav-header" style={{
        "padding": "0 32px",
        "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
        "position": "sticky",
        "top": "0",
        "zIndex": 50,
        "display": "flex",
        "background": "#ffffff",
        "borderBottom": "1px solid #e2e8f0",
        "boxShadow": "0 1px 3px rgba(0,0,0,0.06)",
        "justifyContent": "space-between",
        "alignItems": "center",
        "minHeight": "64px"
      }}>
      <p id="text_4" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#0f172a"}}>{"PantryPilot"}</p>
      <div id="Component_4" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_19" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_20" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/pantry"); }} href="/pantry" {...{"data-navigate-to": "pantry"}}>{"Pantry"}</a>
        <a id="link_21" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/ingredients"); }} href="/ingredients" {...{"data-navigate-to": "ingredients"}}>{"Ingredients"}</a>
        <a id="link_22" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(37, 99, 235, 0.1)",
            "color": "#2563eb",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/recipes"); }} href="/recipes" {...{"data-navigate-to": "recipes"}}>{"Recipes"}</a>
        <a id="link_23" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/meal-plan"); }} href="/meal-plan" {...{"data-navigate-to": "meal-plan"}}>{"Meal Plan"}</a>
        <a id="link_24" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/shopping-list"); }} href="/shopping-list" {...{"data-navigate-to": "shopping-list"}}>{"Shopping List"}</a>
      </div>
    </nav>
    <main id="container_main_4" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <header id="container_header_4" className="app-header">
        <h1 id="h1_4">{"Recipes worth keeping."}</h1>
        <span id="span_4" className="app-eyebrow">{"Your cookbook"}</span>
        <p id="p_13">{"Manage instructions and preparation times, then organize the ingredients and dietary labels behind each recipe."}</p>
        <div id="container_div_12" className="app-actions">
          <CrudButton id="button_4" className="ds-btn ds-btn-primary" label="Add Recipe" action="create" tableId="table-recipe-recipes" entity="Recipe" />
          <a id="a_6" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/meal-plan"); }} href="/meal-plan">{"Open meal plan"}</a>
        </div>
      </header>
      <section id="container_section_9" className="app-highlight">
        <h2 id="h2_10">{"From recipe to weekly plan"}</h2>
        <p id="p_14">{"Review your recipes here, then add planned meals by date on the meal plan page."}</p>
      </section>
      <section id="container_section_10" className="app-widget">
        <h2 id="h2_11">{"Saved recipes"}</h2>
        <p id="p_15">{"Select a recipe to work with its instructions and preparation time."}</p>
        <TableBlock id="table-recipe-recipes" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Manage recipes" options={{
            "showHeader": true,
            "stripedRows": false,
            "showPagination": true,
            "rowsPerPage": 5,
            "actionButtons": true,
            "columns": [
              {
                "label": "Name",
                "column_type": "field",
                "field": "name",
                "type": "str",
                "required": true
              },
              {
                "label": "Preparation time",
                "column_type": "field",
                "field": "preparationTime",
                "type": "int",
                "required": true
              },
              {
                "label": "Instructions",
                "column_type": "field",
                "field": "instructions",
                "type": "str",
                "required": true
              }
            ],
            "formColumns": [
              {
                "column_type": "field",
                "field": "name",
                "label": "name",
                "type": "str",
                "required": true,
                "defaultValue": null,
                "nullable": false
              },
              {
                "column_type": "field",
                "field": "instructions",
                "label": "instructions",
                "type": "str",
                "required": true,
                "defaultValue": null,
                "nullable": false
              },
              {
                "column_type": "field",
                "field": "preparationTime",
                "label": "preparationTime",
                "type": "int",
                "required": true,
                "defaultValue": null,
                "nullable": false
              },
              {
                "column_type": "lookup",
                "path": "recipeIngredients",
                "field": "recipeIngredients",
                "lookup_field": "unit",
                "target_field": "id",
                "target_type": "int",
                "entity": "RecipeIngredient",
                "type": "list",
                "required": false
              },
              {
                "column_type": "lookup",
                "path": "dietaryLabels",
                "field": "dietaryLabels",
                "lookup_field": "name",
                "target_field": "id",
                "target_type": "int",
                "entity": "DietaryLabel",
                "type": "list",
                "required": false
              },
              {
                "column_type": "lookup",
                "path": "plannedMeals",
                "field": "plannedMeals",
                "lookup_field": "date",
                "target_field": "id",
                "target_type": "int",
                "entity": "PlannedMeal",
                "type": "list",
                "required": false
              }
            ]
          }} dataBinding={{"entity": "Recipe", "endpoint": "/recipe/", "row_key_fields": ["id"]}} />
      </section>
      <section id="container_section_11" className="ds-section">
        <h2 id="h2_12" className="ds-heading">{"Required ingredient quantities"}</h2>
        <p id="p_16">{"Each entry links one ingredient from the shared catalog to one recipe and records the quantity and unit that recipe requires."}</p>
        <TableBlock id="table-recipeingredient-recipes" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Manage recipe ingredients" options={{
            "showHeader": true,
            "stripedRows": false,
            "showPagination": true,
            "rowsPerPage": 5,
            "actionButtons": true,
            "columns": [
              {
                "label": "Quantity",
                "column_type": "field",
                "field": "quantity",
                "type": "float",
                "required": true
              },
              {
                "label": "Unit",
                "column_type": "field",
                "field": "unit",
                "type": "str",
                "required": true
              },
              {
                "label": "Created at",
                "column_type": "field",
                "field": "createdAt",
                "type": "datetime",
                "required": true
              },
              {
                "label": "Updated at",
                "column_type": "field",
                "field": "updatedAt",
                "type": "datetime",
                "required": true
              }
            ],
            "formColumns": [
              {
                "column_type": "field",
                "field": "quantity",
                "label": "quantity",
                "type": "float",
                "required": true,
                "defaultValue": null,
                "nullable": false
              },
              {
                "column_type": "field",
                "field": "unit",
                "label": "unit",
                "type": "str",
                "required": true,
                "defaultValue": null,
                "nullable": false
              },
              {
                "column_type": "lookup",
                "path": "recipe",
                "field": "recipe",
                "lookup_field": "name",
                "target_field": "id",
                "target_type": "int",
                "entity": "Recipe",
                "type": "str",
                "required": true
              },
              {
                "column_type": "lookup",
                "path": "ingredient",
                "field": "ingredient",
                "lookup_field": "name",
                "target_field": "id",
                "target_type": "int",
                "entity": "Ingredient",
                "type": "str",
                "required": true
              }
            ]
          }} dataBinding={{"entity": "RecipeIngredient", "endpoint": "/recipeingredient/", "row_key_fields": ["id"]}} />
      </section>
      <section id="container_section_12" className="app-widget">
        <h2 id="h2_13">{"Dietary labels"}</h2>
        <p id="p_17">{"Maintain the labels associated with your recipes."}</p>
        <TableBlock id="table-dietarylabel-recipes" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Manage dietary labels" options={{
            "showHeader": true,
            "stripedRows": false,
            "showPagination": true,
            "rowsPerPage": 5,
            "actionButtons": true,
            "columns": [
              {
                "label": "Name",
                "column_type": "field",
                "field": "name",
                "type": "str",
                "required": true
              },
              {
                "label": "Description",
                "column_type": "field",
                "field": "description",
                "type": "str",
                "required": true
              },
              {
                "label": "Created at",
                "column_type": "field",
                "field": "createdAt",
                "type": "datetime",
                "required": true
              },
              {
                "label": "Updated at",
                "column_type": "field",
                "field": "updatedAt",
                "type": "datetime",
                "required": true
              }
            ],
            "formColumns": [
              {
                "column_type": "field",
                "field": "name",
                "label": "name",
                "type": "str",
                "required": true,
                "defaultValue": null,
                "nullable": false
              },
              {
                "column_type": "field",
                "field": "description",
                "label": "description",
                "type": "str",
                "required": false,
                "defaultValue": null,
                "nullable": true
              },
              {
                "column_type": "lookup",
                "path": "recipes",
                "field": "recipes",
                "lookup_field": "name",
                "target_field": "id",
                "target_type": "int",
                "entity": "Recipe",
                "type": "list",
                "required": false
              }
            ]
          }} dataBinding={{"entity": "DietaryLabel", "endpoint": "/dietarylabel/", "row_key_fields": ["id"]}} />
      </section>
    </main>
      <PageExtras page="Recipes" />
    </div>
  );
};

export default Recipes;
