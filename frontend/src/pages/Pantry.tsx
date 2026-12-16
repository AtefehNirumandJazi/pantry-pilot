import React from "react";
import { useNavigate } from "react-router-dom";
import { PageExtras } from "../extensions.runtime";
import { ChartBlock } from "../components/runtime/ChartBlock";
import { TableBlock } from "../components/runtime/TableBlock";
import { CrudButton } from "../components/runtime/CrudButton";

const Pantry: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-pantry" style={{
            "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
            "minHeight": "100vh",
            "background": "#f8fafc",
            "color": "#0f172a"
          }}>
    <nav id="container_nav_2" className="assistant-nav-header" style={{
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
      <p id="text_2" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#0f172a"}}>{"PantryPilot"}</p>
      <div id="Component_2" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_7" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_8" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(37, 99, 235, 0.1)",
            "color": "#2563eb",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/pantry"); }} href="/pantry" {...{"data-navigate-to": "pantry"}}>{"Pantry"}</a>
        <a id="link_9" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/ingredients"); }} href="/ingredients" {...{"data-navigate-to": "ingredients"}}>{"Ingredients"}</a>
        <a id="link_10" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/recipes"); }} href="/recipes" {...{"data-navigate-to": "recipes"}}>{"Recipes"}</a>
        <a id="link_11" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/meal-plan"); }} href="/meal-plan" {...{"data-navigate-to": "meal-plan"}}>{"Meal Plan"}</a>
        <a id="link_12" style={{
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
    <main id="container_main_2" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <header id="container_header_2" className="app-header">
        <h1 id="h1_2">{"What’s in the pantry?"}</h1>
        <span id="span_2" className="app-eyebrow">{"Inventory"}</span>
        <p id="p_7">{"Keep quantities and expiry dates accurate so you can plan with confidence. Use the table headers to find and sort items."}</p>
        <div id="container_div_10" className="app-actions">
          <CrudButton id="button_2" className="ds-btn ds-btn-primary" label="Add PantryItem" action="create" tableId="table-pantryitem-pantry" entity="PantryItem" />
          <a id="a_4" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/shopping-list"); }} href="/shopping-list">{"Review shopping list"}</a>
        </div>
      </header>
      <section id="container_section_5" className="ds-section">
        <h2 id="h2_6" className="ds-heading">{"Pantry inventory"}</h2>
        <p id="p_8">{"Each pantry entry is linked to one ingredient in the shared catalog. Record the household quantity and unit, with an optional expiry date."}</p>
        <TableBlock id="table-pantryitem-pantry" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Manage pantry items" options={{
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
      <section id="container_section_6" className="app-widget">
        <h2 id="h2_7">{"Quantity by unit"}</h2>
        <p id="p_9">{"Quantities are grouped by their recorded unit; compare values within a unit rather than across different units."}</p>
        <ChartBlock id="Pantry_quantity_by_unit" className="bar-chart-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "400px", "borderRadius": "12px"}} chartType="bar-chart" title="Pantry quantity by unit" color="#3498db" chart={{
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
              "name": "Quantity",
              "label": "Quantity",
              "color": "#3498db",
              "dataSource": "pantryitem",
              "endpoint": "/pantryitem/",
              "labelField": "unit",
              "dataField": "quantity",
              "aggregation": "sum"
            }
          ]} />
      </section>
    </main>
      <PageExtras page="Pantry" />
    </div>
  );
};

export default Pantry;
