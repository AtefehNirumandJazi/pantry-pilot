import React from "react";
import { useNavigate } from "react-router-dom";
import { PageExtras } from "../extensions.runtime";
import { TableBlock } from "../components/runtime/TableBlock";
import { MetricCardBlock } from "../components/runtime/MetricCardBlock";
import { FormBlock } from "../components/runtime/FormBlock";

const Dashboard: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-dashboard" style={{
    "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "minHeight": "100vh",
    "background": "#f8fafc",
    "color": "#0f172a"
  }}>
    <nav id="container_nav" className="assistant-nav-header" style={{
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
      <p id="text" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#0f172a"}}>{"PantryPilot"}</p>
      <div id="Component" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(37, 99, 235, 0.1)",
            "color": "#2563eb",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_2" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/pantry"); }} href="/pantry" {...{"data-navigate-to": "pantry"}}>{"Pantry"}</a>
        <a id="link_3" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/ingredients"); }} href="/ingredients" {...{"data-navigate-to": "ingredients"}}>{"Ingredients"}</a>
        <a id="link_4" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/recipes"); }} href="/recipes" {...{"data-navigate-to": "recipes"}}>{"Recipes"}</a>
        <a id="link_5" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#64748b",
            "borderRadius": "8px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/meal-plan"); }} href="/meal-plan" {...{"data-navigate-to": "meal-plan"}}>{"Meal Plan"}</a>
        <a id="link_6" style={{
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
    <main id="container_main" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <header id="container_header" className="app-header">
        <h1 id="h1">{"Your kitchen, in view."}</h1>
        <span id="span" className="app-eyebrow">{"PantryPilot / Overview"}</span>
        <p id="p">{"Keep pantry supplies, favorite recipes and meal plans together in one place."}</p>
        <div id="container_div" className="app-actions">
          <a id="a" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/pantry"); }} href="/pantry">{"Open pantry"}</a>
          <a id="a_2" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/meal-plan"); }} href="/meal-plan">{"View meal plan"}</a>
        </div>
      </header>
      <section id="container_section" className="app-highlight">
        <h2 id="h2">{"Plan around what you have"}</h2>
        <p id="p_2">{"Check your pantry before choosing recipes, then review the ingredients you need for the week."}</p>
        <a id="a_3" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/recipes"); }} href="/recipes">{"Browse recipes →"}</a>
      </section>
      <section id="container_section_2" className="ds-section">
        <div id="container_div_2" className="ds-grid-2">
          <div id="container_div_3" className="app-widget">
            <h2 id="h2_2">{"Pantry items"}</h2>
            <p id="p_3">{"Everything currently recorded in your pantry."}</p>
            <MetricCardBlock id="metric_card" className="metric-card-component" styles={{"width": "100%", "margin": "8px 0", "minHeight": "140px"}} metric={{
                "metricTitle": "Total pantry items",
                "format": "number",
                "valueColor": "#2c3e50",
                "valueSize": 32,
                "showTrend": false,
                "positiveColor": "#27ae60",
                "negativeColor": "#e74c3c",
                "value": 0
              }} dataBinding={{"entity": "PantryItem", "endpoint": "/pantryitem/", "row_key_fields": ["id"], "aggregation": "count"}} />
          </div>
          <div id="container_div_4" className="app-widget">
            <h2 id="h2_3">{"Saved recipes"}</h2>
            <p id="p_4">{"Recipes available to add to a meal plan."}</p>
            <MetricCardBlock id="metric_card_2" className="metric-card-component" styles={{"width": "100%", "margin": "8px 0", "minHeight": "140px"}} metric={{
                "metricTitle": "Total recipes",
                "format": "number",
                "valueColor": "#2c3e50",
                "valueSize": 32,
                "showTrend": false,
                "positiveColor": "#27ae60",
                "negativeColor": "#e74c3c",
                "value": 0
              }} dataBinding={{"entity": "Recipe", "endpoint": "/recipe/", "row_key_fields": ["id"], "aggregation": "count"}} />
          </div>
        </div>
      </section>
      <section id="container_section_3" className="app-widget">
        <h2 id="h2_4">{"Pantry dates at a glance"}</h2>
        <p id="p_5">{"Review the expiry dates recorded for your supplies."}</p>
        <TableBlock id="table-pantryitem-dashboard" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Pantry expiry dates" options={{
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
      <section id="container_section_4" className="app-form">
        <h2 id="h2_5">{"Quick add to pantry"}</h2>
        <p id="p_6">{"Record a new item while it’s fresh in mind."}</p>
        <FormBlock id="form" endpoint="/pantryitem/" entity="PantryItem" fields={[
            {
              "name": "quick_quantity",
              "field": "quantity",
              "type": "float"
            },
            {
              "name": "quick_unit",
              "field": "unit",
              "type": "str"
            },
            {
              "name": "quick_expiry",
              "field": "expiryDate",
              "type": "date"
            }
          ]} submitLabel="Add pantry item">
          <div style={{"marginBottom": "16px"}}>
          <label htmlFor="quick_name" style={{"display": "block", "marginBottom": "5px", "fontWeight": "500"}}>{"Name"}<span style={{"color": "#ef4444", "marginLeft": "2px"}}>*</span></label>
          <input type="text" id="quick_name" style={{"padding": "6px 10px", "border": "1px solid #cbd5e1", "borderRadius": "4px", "fontFamily": "inherit", "width": "100%", "boxSizing": "border-box"}} required={true} {...{"name": "quick_name"}} />
          </div>
          <div style={{"marginBottom": "16px"}}>
          <label htmlFor="quick_quantity" style={{"display": "block", "marginBottom": "5px", "fontWeight": "500"}}>{"Quantity"}<span style={{"color": "#ef4444", "marginLeft": "2px"}}>*</span></label>
          <input type="number" id="quick_quantity" style={{"padding": "6px 10px", "border": "1px solid #cbd5e1", "borderRadius": "4px", "fontFamily": "inherit", "width": "100%", "boxSizing": "border-box"}} required={true} min={0.0} {...{"name": "quick_quantity"}} />
          </div>
          <div style={{"marginBottom": "16px"}}>
          <label htmlFor="quick_unit" style={{"display": "block", "marginBottom": "5px", "fontWeight": "500"}}>{"Unit"}<span style={{"color": "#ef4444", "marginLeft": "2px"}}>*</span></label>
          <input type="text" id="quick_unit" style={{"padding": "6px 10px", "border": "1px solid #cbd5e1", "borderRadius": "4px", "fontFamily": "inherit", "width": "100%", "boxSizing": "border-box"}} required={true} {...{"name": "quick_unit"}} />
          </div>
          <div style={{"marginBottom": "16px"}}>
          <label htmlFor="quick_expiry" style={{"display": "block", "marginBottom": "5px", "fontWeight": "500"}}>{"Expiry date"}<span style={{"color": "#ef4444", "marginLeft": "2px"}}>*</span></label>
          <input type="date" id="quick_expiry" style={{"padding": "6px 10px", "border": "1px solid #cbd5e1", "borderRadius": "4px", "fontFamily": "inherit", "width": "100%", "boxSizing": "border-box"}} required={true} {...{"name": "quick_expiry"}} />
          </div>
        </FormBlock>
      </section>
    </main>
      <PageExtras page="Dashboard" />
    </div>
  );
};

export default Dashboard;
