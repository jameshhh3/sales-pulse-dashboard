# Retail Sales & Profitability Dashboard

A static, interactive dashboard built from the supplied sales workbook. It runs in a browser with no build step or third-party JavaScript dependencies.

## Open locally

Open index.html in a web browser. Use the Year, Customer Segment, and Product Category filters to update the KPIs, quarterly trend, and breakdown charts.

## Live dashboard

The published dashboard is available at https://jameshhh3.github.io/sales-pulse-dashboard/.

## Current dashboard features

- Filter-aware comparison of the latest selected year with the prior year, including sales growth and profit-margin movement.
- Leading category contribution to selected sales and profit.
- Largest loss-making product sub-category within the current filter selection.
- Year, customer segment, and product category filters update all charts and headline figures.
- Groups with fewer than five source lines in selected dimensions are combined into Other.

## Suggested professional enhancements

1. Confirm the source currency and display it consistently in values, charts, and exports.
2. Add sales and profit targets so performance can be compared with plan.
3. Add monthly trends and seasonality, plus a year-to-date comparison.
4. Add discount and shipping-cost diagnostics to help investigate low-margin products.
5. Add downloadable CSV/PDF summaries and a clear last refreshed date.
6. Add an accessible mobile review, keyboard navigation, and branded theme based on your company colors/logo.

## Data and calculations

- Source: one worksheet, Raw Data, with 8,399 sales lines spanning 2020–2023.
- Sales, Profit, and Units are sums from the source. Profit Margin is total Profit divided by total Sales.
- Quarterly trend and filters use grouped values by Year, Quarter, Customer Segment, and Product Category.
- Division, Shipping Mode, and Product Sub-Category summaries are grouped by Year, Customer Segment, and Product Category. Dimension values with fewer than five lines inside a group are rolled into **Other**.
- The dashboard package contains grouped summaries only. It excludes customer names, order IDs, age, gender, district, and individual product names.
- The source does not specify a currency, so amounts display without a currency symbol.
- 63 lines have no Product Base Margin; that field is not used in the dashboard.

## Files

- index.html — dashboard interface and interactive charts.
- data.js — grouped dashboard data derived from the workbook.
