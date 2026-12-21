# Retail Sales & Profitability Dashboard

[Open the dashboard](https://jameshhh3.github.io/sales-pulse-dashboard/?v=verified-report-summaries) · [Open the sales assistant](https://jameshhh3.github.io/sales-pulse-dashboard/?v=verified-report-summaries#chat)

The MIS DATA summary covers 8,399 sales lines in 48 months from January 2020 through December 2023. The workbook was last modified on 5 December 2026. Amounts use MYR as the display currency.

## Explore the data

- Filter by year, customer segment, category, division or shipping mode. Reset restores the full selection.
- Tap a month to compare years. Switch between sales, profit, margin and units. The sales mix legend applies the selected group as a filter.
- Use Annual to compare sales, profit and margin. A dash means there is no comparable positive prior base for percentage growth.
- Search rankings by product subcategory, category, division, district, customer segment or shipping mode. The All years setting includes the entire period. Profit change compares 2023 with 2022 and requires both years.
- Export CSV saves summary tables for the main filters. Print / PDF uses the browser print dialog. WhatsApp opens a draft with dashboard metrics and a link that carries the selected filters. You choose the recipient and send the message.

## Chat memory

The published assistant calculates answers in the browser. Try “Kuching sales in 2023” followed by “What about 2022?” Use **Set my name** to save a preferred name. **Questions** lets you search previous questions and resume conversations. **New chat** starts a separate conversation. **Clear history** removes the stored conversations for this dashboard in this browser after confirmation. Remove the saved name separately under **Edit name**.

The browser stores up to 500 exchanges in the current browser profile. The public chatbot answers from grouped sales figures and checked report summaries. The Windows dashboard hosts the local API settings, Excel calculations through WrenAI and the RAGFlow connection when configured.

Try “Which division made the most profit in 2023?”, “How many orders were there in Q4 2022?” or “Why do Tables lose money?” These answers cite pages 24, 234 and 104 of the Sales Report 2020–2023. Distinct order figures count each order ID once per selected company-wide year or quarter. Adding counts across periods can count an order twice.

## Data notes

The public page loads grouped figures from Supabase when available and uses the published snapshot in `data.js` as a fallback. Four grouped tables cover geography, products, months and discounts. Each is a separate summary of the same source lines. Sum each measure within one table and calculate margin as total profit divided by total sales. The dashboard displays amounts in MYR. The workbook does not specify a currency. Missing product base margins do not affect realized margin.

The report citations apply to the verified workbook snapshot. When refreshing the source, recheck the report figures and page references against the new workbook before republishing them.
