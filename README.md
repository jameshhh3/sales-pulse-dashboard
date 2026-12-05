# Sales Pulse: Retail Performance Dashboard

A static, interactive dashboard built from the supplied sales workbook. It runs in a browser with no build step or third-party JavaScript dependencies.

## Open locally

Open index.html in a web browser. Use the Year, Customer Segment, and Product Category filters to update the KPIs, quarterly trend, and breakdown charts.

## GitHub Pages

1. Create a repository and add the contents of this folder to its root.
2. In the repository settings, open **Pages**.
3. Select **Deploy from a branch**, choose main and the root folder, then save.
4. Open the Pages URL GitHub provides.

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
