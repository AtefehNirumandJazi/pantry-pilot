import React from "react";
import { useNavigate } from "react-router-dom";
import { PageExtras } from "../extensions.runtime";
import { TableBlock } from "../components/runtime/TableBlock";

const ShoppingList: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-shopping-list" style={{
            "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
            "minHeight": "100vh",
            "background": "#f8fafc",
            "color": "#0f172a"
          }}>
    <nav id="container_nav_6" className="assistant-nav-header" style={{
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
      <p id="text_6" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#0f172a"}}>{"PantryPilot"}</p>
      <div id="Component_6" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_31" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_32" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/pantry"); }} href="/pantry" {...{"data-navigate-to": "pantry"}}>{"Pantry"}</a>
        <a id="link_33" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/ingredients"); }} href="/ingredients" {...{"data-navigate-to": "ingredients"}}>{"Ingredients"}</a>
        <a id="link_34" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/recipes"); }} href="/recipes" {...{"data-navigate-to": "recipes"}}>{"Recipes"}</a>
        <a id="link_35" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/meal-plan"); }} href="/meal-plan" {...{"data-navigate-to": "meal-plan"}}>{"Meal Plan"}</a>
        <a id="link_36" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(37, 99, 235, 0.1)",
            "color": "#2563eb",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/shopping-list"); }} href="/shopping-list" {...{"data-navigate-to": "shopping-list"}}>{"Shopping List"}</a>
      </div>
    </nav>
    <main id="container_main_6" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <header id="container_header_6" className="app-header">
        <h1 id="h1_6">{"Before you shop."}</h1>
        <span id="span_6" className="app-eyebrow">{"Shopping preparation"}</span>
        <p id="p_22">{"Compare ingredients required by recipes with what is recorded in your pantry."}</p>
        <div id="container_div_14" className="app-actions">
          <a id="a_8" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/meal-plan"); }} href="/meal-plan">{"Review meal plan"}</a>
          <a id="a_9" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/pantry"); }} href="/pantry">{"Check pantry"}</a>
        </div>
      </header>
      <section id="container_section_16" className="ds-section">
        <h2 id="h2_17" className="ds-heading">{"Check quantities and units"}</h2>
        <p id="p_23">{"Use the planned meals’ recipe requirements and the recorded pantry supplies to work out what is needed. Compare matching ingredients and units; planning meals does not reduce pantry quantities."}</p>
      </section>
      <section id="container_section_17" className="app-widget">
        <h2 id="h2_18">{"Ingredients required by recipes"}</h2>
        <p id="p_24">{"Review recorded quantities and units for recipe ingredients."}</p>
        <TableBlock id="table-recipeingredient-shopping-list" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Recipe ingredient quantities" options={{
            "showHeader": true,
            "stripedRows": false,
            "showPagination": true,
            "rowsPerPage": 5,
            "actionButtons": false,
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
      <section id="container_section_18" className="app-widget">
        <h2 id="h2_19">{"Available pantry supplies"}</h2>
        <p id="p_25">{"Use the pantry to update amounts after shopping."}</p>
        <TableBlock id="table-pantryitem-shopping-list" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Pantry quantities for shopping" options={{
            "showHeader": true,
            "stripedRows": false,
            "showPagination": true,
            "rowsPerPage": 5,
            "actionButtons": false,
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
                "label": "Expiry date",
                "column_type": "field",
                "field": "expiryDate",
                "type": "date",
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
                "column_type": "field",
                "field": "expiryDate",
                "label": "expiryDate",
                "type": "date",
                "required": false,
                "defaultValue": null,
                "nullable": true
              },
              {
                "column_type": "lookup",
                "path": "ingredient",
                "field": "ingredient",
                "lookup_field": "name",
                "target_field": "id",
                "target_type": "int",
                "entity": "Ingredient",
                "type": "list",
                "required": false
              }
            ]
          }} dataBinding={{"entity": "PantryItem", "endpoint": "/pantryitem/", "row_key_fields": ["id"]}} />
      </section>
      <section id="container_section_19" className="app-note">
        <h2 id="h2_20">{"Keep the list accurate"}</h2>
        <p id="p_26">{"Ingredient names and pantry names can differ. Check their units and amounts in the ingredient library and pantry before purchasing."}</p>
      </section>
    </main>
      <PageExtras page="ShoppingList" />
    </div>
  );
};

export default ShoppingList;
