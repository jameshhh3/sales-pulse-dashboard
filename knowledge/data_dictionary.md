# Sales Pulse Dashboard — Data Dictionary

## Source
The dashboard loads grouped summaries from the public GitHub file `data.js`.
The source workbook contained 8,399 sales lines covering 2020–2023.

## facts array
Each row uses this positional schema:
0. year
1. customer segment
2. product category
3. division
4. district
5. shipping mode
6. sales
7. profit
8. units
9. shipping cost
10. source-line count

## productFacts array
0. year
1. customer segment
2. product category
3. division
4. shipping mode
5. product sub-category
6. sales
7. profit
8. units
9. shipping cost
10. source-line count

## monthFacts array
0. year
1. month
2. customer segment
3. product category
4. division
5. shipping mode
6. sales
7. profit
8. units
9. shipping cost
10. source-line count

## discountFacts array
0. year
1. customer segment
2. product category
3. division
4. shipping mode
5. discount rate
6. sales
7. profit
8. units
9. shipping cost
10. source-line count

## Important limitations
The dataset is aggregated. It does not contain individual order IDs, customer names, ages, genders, or individual product names. District is included only as a grouped dimension.

The source does not specify currency. The dashboard currently displays MYR (RM) based on a user instruction, but the underlying source currency has not been independently verified.
