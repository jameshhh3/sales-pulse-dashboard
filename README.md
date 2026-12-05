# Retail Sales & Profitability Dashboard

A static, interactive dashboard built from grouped summaries of the supplied sales workbook. It runs in a browser with no build step or third-party JavaScript dependencies.

## Live dashboard

https://jameshhh3.github.io/sales-pulse-dashboard/

## Use

Open `index.html` locally or visit the live link. Filter by year, customer segment, product category, division, and shipping mode. Choose Sales or Profit in the monthly trend. In Performance breakdown, select a dimension and ranking metric to update the ranked bar chart, sales-mix donut, and detailed table together. Profit Change is fixed to full-year 2022 versus full-year 2023. Export filtered, aggregated tables to CSV or use Print / Save PDF.

## Features

- Filter-aware KPI cards for sales, profit, margin, and units, displayed as MYR (RM) per user confirmation.
- Annual sales, profit, and margin cards for 2020–2023, accented by a coordinated four-color year palette.
- Monthly Sales or Profit trend across all reported months.
- Interactive bar chart and sales-mix donut for the selected product sub-category, product category, division, district, customer segment, or shipping mode. Both visuals update with the dimension, metric, and dashboard filters.
- Sortable breakdown table with sales, profit, profit margin, and 2022–2023 profit change for every group in the selected dimension.
- Filter-aware category, segment, division, shipping mode, discount, and sub-category analysis.
- Shipping-cost diagnostic by delivery mode, including freight cost as a share of that mode's sales.
- CSV export of filtered aggregates and browser print-to-PDF.
- Responsive layout, coordinated colorful accents, keyboard focus styles, labelled controls, and chart descriptions.

## Data and calculation notes

- Source: one worksheet, Raw Data, with 8,399 sales lines spanning 2020–2023 and 12 months per year.
- Sales, Profit, Units, and Shipping Cost are sums from the source. Profit Margin is total Profit divided by total Sales. Freight share is Shipping Cost divided by sales for the same delivery mode.
- The source does not specify a currency. Amounts are displayed in MYR (RM) based on the user's instruction; this does not verify the source currency.
- Profit change in the ranking view is the absolute difference between full-year 2023 profit and full-year 2022 profit, filtered to the current segment/category/division/shipping selection.
- Discount comparisons are descriptive and do not imply that discount levels caused changes in profit or margin. Rare discount bands are combined; margins for groups with fewer than five lines are suppressed.
- The dashboard package contains grouped summaries only. It excludes row/order IDs, customer names, age, gender, and individual product names. District is included only as a grouped business dimension.
- 63 lines have no Product Base Margin; that field is not used in the dashboard.
- Dashboard build date: 5 Dec 2026. This is the build date, not a source-data refresh timestamp.

## Inputs for further branding

- Annual sales and profit targets (and whether targets should respond to segment/category filters).
- Company logo, preferred colors, and any brand font guidance.

## Files

- `index.html` — dashboard interface, metrics, filters, and interactive charts.
- `data.js` — grouped summaries derived from the workbook; no customer or order identifiers.

