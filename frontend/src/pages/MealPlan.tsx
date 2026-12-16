import React from "react";
import { useNavigate } from "react-router-dom";
import { PageExtras } from "../extensions.runtime";
import { TableBlock } from "../components/runtime/TableBlock";
import { CrudButton } from "../components/runtime/CrudButton";

const MealPlan: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-meal-plan" style={{
            "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
            "minHeight": "100vh",
            "background": "#f8fafc",
            "color": "#0f172a"
          }}>
    <nav id="container_nav_5" className="assistant-nav-header" style={{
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
      <p id="text_5" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#0f172a"}}>{"PantryPilot"}</p>
      <div id="Component_5" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_25" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_26" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/pantry"); }} href="/pantry" {...{"data-navigate-to": "pantry"}}>{"Pantry"}</a>
        <a id="link_27" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/ingredients"); }} href="/ingredients" {...{"data-navigate-to": "ingredients"}}>{"Ingredients"}</a>
        <a id="link_28" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/recipes"); }} href="/recipes" {...{"data-navigate-to": "recipes"}}>{"Recipes"}</a>
        <a id="link_29" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(37, 99, 235, 0.1)",
            "color": "#2563eb",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/meal-plan"); }} href="/meal-plan" {...{"data-navigate-to": "meal-plan"}}>{"Meal Plan"}</a>
        <a id="link_30" style={{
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
    <main id="container_main_5" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <header id="container_header_5" className="app-header">
        <h1 id="h1_5">{"Make room for good meals."}</h1>
        <span id="span_5" className="app-eyebrow">{"Weekly planning"}</span>
        <p id="p_18">{"Create a week, then record each planned meal by date. Your saved recipes are available on the recipes page."}</p>
        <div id="container_div_13" className="app-actions">
          <CrudButton id="button_5" className="ds-btn ds-btn-primary" label="Add MealPlan" action="create" tableId="table-mealplan-meal-plan" entity="MealPlan" />
          <a id="a_7" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/shopping-list"); }} href="/shopping-list">{"View shopping list"}</a>
        </div>
      </header>
      <section id="container_section_13" className="app-highlight">
        <h2 id="h2_14">{"A week at a time"}</h2>
        <p id="p_19">{"Use the week’s start date to keep your plans organized, and the planned meal dates to see what belongs on each day."}</p>
      </section>
      <section id="container_section_14" className="app-widget">
        <h2 id="h2_15">{"Plan weeks"}</h2>
        <p id="p_20">{"Select a week to edit or remove its plan."}</p>
        <TableBlock id="table-mealplan-meal-plan" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Manage weekly meal plans" options={{
            "showHeader": true,
            "stripedRows": false,
            "showPagination": true,
            "rowsPerPage": 5,
            "actionButtons": true,
            "columns": [
              {
                "label": "Week start date",
                "column_type": "field",
                "field": "weekStartDate",
                "type": "date",
                "required": true
              }
            ],
            "formColumns": [
              {
                "column_type": "field",
                "field": "weekStartDate",
                "label": "weekStartDate",
                "type": "date",
                "required": true,
                "defaultValue": null,
                "nullable": false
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
          }} dataBinding={{"entity": "MealPlan", "endpoint": "/mealplan/", "row_key_fields": ["id"]}} />
      </section>
      <section id="container_section_15" className="ds-section">
        <h2 id="h2_16" className="ds-heading">{"Meals on the calendar"}</h2>
        <p id="p_21">{"Each planned meal has a date and links to one recipe within its meal plan. Planning a meal does not change pantry quantities."}</p>
        <TableBlock id="table-plannedmeal-meal-plan" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Manage planned meals" options={{
            "showHeader": true,
            "stripedRows": false,
            "showPagination": true,
            "rowsPerPage": 5,
            "actionButtons": true,
            "columns": [
              {
                "label": "Date",
                "column_type": "field",
                "field": "date",
                "type": "date",
                "required": true
              }
            ],
            "formColumns": [
              {
                "column_type": "field",
                "field": "date",
                "label": "date",
                "type": "date",
                "required": true,
                "defaultValue": null,
                "nullable": false
              },
              {
                "column_type": "lookup",
                "path": "mealPlan",
                "field": "mealPlan",
                "lookup_field": "weekStartDate",
                "target_field": "id",
                "target_type": "int",
                "entity": "MealPlan",
                "type": "str",
                "required": true
              },
              {
                "column_type": "lookup",
                "path": "plannedMealRecipe",
                "field": "plannedMealRecipe",
                "lookup_field": "name",
                "target_field": "id",
                "target_type": "int",
                "entity": "Recipe",
                "type": "str",
                "required": true
              }
            ]
          }} dataBinding={{"entity": "PlannedMeal", "endpoint": "/plannedmeal/", "row_key_fields": ["id"]}} />
      </section>
    </main>
      <PageExtras page="MealPlan" />
    </div>
  );
};

export default MealPlan;
