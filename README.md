# Retail Sales & Profitability Dashboard

A static, interactive dashboard built from grouped summaries of the supplied sales workbook. It runs in a browser with no build step or third-party JavaScript dependencies.

## Live dashboard

https://jameshhh3.github.io/sales-pulse-dashboard/

## Use

Open `index.html` locally or visit the live link. Filter by year, customer segment, and product category. Choose Sales or Profit in the monthly trend. Export the currently filtered, aggregated tables to CSV or use Print / Save PDF. All 12 months are present in each source year, so year comparisons represent full years through December.

## Features

- KPI cards for sales, profit, profit margin, and units, displayed as MYR (RM) per user confirmation.
- Filter-aware monthly sales or profit trend across 2020–2023.
- Performance signals compare the selected year with its preceding year, plus category contribution and sub-category loss/margin watch.
- Category, segment, division, shipping mode, and sub-category views.
- Shipping-cost diagnostic by delivery mode, including freight as a share of sales.
- Discount profile with observed sales, margin, and line counts; groups below five lines are combined into Other. Results are descriptive, not causal.
- CSV export of filtered aggregates and browser print-to-PDF.
- Responsive layout, keyboard focus styles, labelled controls, and chart descriptions.

## Data and calculation notes

- Source: one worksheet, Raw Data, with 8,399 sales lines spanning 2020–2023.
- Sales, Profit, Units, and Shipping Cost are sums from the source. Profit Margin is total Profit divided by total Sales. Freight share is Shipping Cost divided by Sales.
- The source does not specify a currency. Amounts are displayed in MYR (RM) based on the user's instruction; this does not verify the source currency.
- Discount comparisons describe observed values and do not imply that discount levels caused a change in profit or margin.
- The dashboard package contains grouped summaries only. It excludes customer names, order IDs, age, gender, district, and individual product names.
- 63 lines have no Product Base Margin; that field is not used in the dashboard.
- Dashboard build date: 5 Dec 2026. This is the build date, not a source-data refresh timestamp.

## Next inputs for a more tailored version

- Annual sales and profit targets (and whether targets should be filtered by segment/category).
- Company logo, preferred colors, and any brand font guidance.

## Files

- `index.html` — dashboard interface, metrics, and interactive charts.
- `data.js` — grouped summaries derived from the workbook.

