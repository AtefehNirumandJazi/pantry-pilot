import React from "react";
import { useNavigate } from "react-router-dom";
import { PageExtras } from "../extensions.runtime";
import { ChartBlock } from "../components/runtime/ChartBlock";
import { TableBlock } from "../components/runtime/TableBlock";
import { CrudButton } from "../components/runtime/CrudButton";

const Ingredients: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-ingredients" style={{
            "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
            "minHeight": "100vh",
            "background": "#f8fafc",
            "color": "#0f172a"
          }}>
    <nav id="container_nav_3" className="assistant-nav-header" style={{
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
      <p id="text_3" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#0f172a"}}>{"PantryPilot"}</p>
      <div id="Component_3" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_13" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_14" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/pantry"); }} href="/pantry" {...{"data-navigate-to": "pantry"}}>{"Pantry"}</a>
        <a id="link_15" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(37, 99, 235, 0.1)",
            "color": "#2563eb",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/ingredients"); }} href="/ingredients" {...{"data-navigate-to": "ingredients"}}>{"Ingredients"}</a>
        <a id="link_16" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/recipes"); }} href="/recipes" {...{"data-navigate-to": "recipes"}}>{"Recipes"}</a>
        <a id="link_17" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/meal-plan"); }} href="/meal-plan" {...{"data-navigate-to": "meal-plan"}}>{"Meal Plan"}</a>
        <a id="link_18" style={{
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
    <main id="container_main_3" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <header id="container_header_3" className="app-header">
        <h1 id="h1_3">{"Ingredient library"}</h1>
        <span id="span_3" className="app-eyebrow">{"Kitchen reference"}</span>
        <p id="p_10">{"Keep names and units consistent across the ingredients used in recipes."}</p>
        <div id="container_div_11" className="app-actions">
          <CrudButton id="button_3" className="ds-btn ds-btn-primary" label="Add Ingredient" action="create" tableId="table-ingredient-ingredients" entity="Ingredient" />
          <a id="a_5" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/recipes"); }} href="/recipes">{"Go to recipes"}</a>
        </div>
      </header>
      <section id="container_section_7" className="app-widget">
        <h2 id="h2_8">{"Ingredient catalog"}</h2>
        <p id="p_11">{"Alternate names can help you recognize the same ingredient under different names."}</p>
        <TableBlock id="table-ingredient-ingredients" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Manage ingredients" options={{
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
                "label": "Default unit",
                "column_type": "field",
                "field": "defaultUnit",
                "type": "str",
                "required": true
              },
              {
                "label": "Alternate names",
                "column_type": "field",
                "field": "alternateNames",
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
                "field": "defaultUnit",
                "label": "defaultUnit",
                "type": "str",
                "required": false,
                "defaultValue": null,
                "nullable": true
              },
              {
                "column_type": "field",
                "field": "alternateNames",
                "label": "alternateNames",
                "type": "str",
                "required": false,
                "defaultValue": null,
                "nullable": true
              },
              {
                "column_type": "lookup",
                "path": "recipeIngredientEntries",
                "field": "recipeIngredientEntries",
                "lookup_field": "unit",
                "target_field": "id",
                "target_type": "int",
                "entity": "RecipeIngredient",
                "type": "list",
                "required": false
              },
              {
                "column_type": "lookup",
                "path": "pantryItems",
                "field": "pantryItems",
                "lookup_field": "unit",
                "target_field": "id",
                "target_type": "int",
                "entity": "PantryItem",
                "type": "str",
                "required": true
              }
            ]
          }} dataBinding={{"entity": "Ingredient", "endpoint": "/ingredient/", "row_key_fields": ["id"]}} />
      </section>
      <section id="container_section_8" className="app-widget">
        <h2 id="h2_9">{"Ingredients by default unit"}</h2>
        <p id="p_12">{"A quick look at how units are used across the library."}</p>
        <ChartBlock id="Ingredient_count_by_default_unit" className="bar-chart-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "400px", "borderRadius": "12px"}} chartType="bar-chart" title="Ingredient count by default unit" color="#3498db" chart={{
            "barWidth": 30,
            "orientation": "vertical",
            "showGrid": true,
            "showLegend": true,
            "showTooltip": true,
            "stacked": false,
            "animate": true,
            "legendPosition": "top",
            "gridColor": "#e0e0e0",
            "barGap": 4
          }} series={[
            {
              "name": "Ingredient_count_by_default_unit",
              "label": "Ingredient count by default unit",
              "color": "#3498db",
              "dataSource": "ingredient",
              "endpoint": "/ingredient/",
              "labelField": "defaultUnit",
              "aggregation": "count"
            }
          ]} />
      </section>
    </main>
      <PageExtras page="Ingredients" />
    </div>
  );
};

export default Ingredients;
