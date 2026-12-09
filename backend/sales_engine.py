import re
from collections import defaultdict


def _sum_rows(rows):
    return {
        "sales": round(sum(float(r[6]) for r in rows), 2),
        "profit": round(sum(float(r[7]) for r in rows), 2),
        "units": int(sum(float(r[8]) for r in rows)),
        "shipping_cost": round(sum(float(r[9]) for r in rows), 2),
        "source_lines": int(sum(float(r[10]) for r in rows)),
    }


def _margin(totals):
    sales = totals["sales"]
    return round((totals["profit"] / sales) * 100, 2) if sales else None


def _group(rows, index, label):
    groups = defaultdict(list)
    for row in rows:
        groups[str(row[index])].append(row)

    result = []
    for name, grouped_rows in groups.items():
        totals = _sum_rows(grouped_rows)
        result.append({
            label: name,
            **totals,
            "profit_margin_percent": _margin(totals),
        })
    return sorted(result, key=lambda item: item["sales"], reverse=True)


def build_analysis_context(data, question):
    facts = data.get("facts", [])
    q = question.lower()

    year_match = re.search(r"\b(20\d{2})\b", q)
    selected_year = int(year_match.group(1)) if year_match else None
    rows = [r for r in facts if selected_year is None or int(r[0]) == selected_year]

    totals = _sum_rows(rows)
    summary = data.get("summary", {})

    years = sorted({int(r[0]) for r in facts})
    annual = []
    for year in years:
        year_rows = [r for r in facts if int(r[0]) == year]
        year_totals = _sum_rows(year_rows)
        annual.append({
            "year": year,
            **year_totals,
            "profit_margin_percent": _margin(year_totals),
        })

    dimension_map = [
        (["division"], 3, "division"),
        (["district"], 4, "district"),
        (["segment", "customer"], 1, "segment"),
        (["category"], 2, "category"),
        (["shipping", "ship mode", "delivery"], 5, "shipping_mode"),
    ]
    dimension = next(
        (item for item in dimension_map if any(term in q for term in item[0])),
        None,
    )

    breakdown = None
    if dimension:
        breakdown = _group(rows, dimension[1], dimension[2])[:10]

    product_breakdown = None
    if any(term in q for term in ["product", "sub-category", "subcategory"]):
        product_rows = data.get("productFacts", [])
        if selected_year is not None:
            product_rows = [r for r in product_rows if int(r[0]) == selected_year]
        product_groups = defaultdict(list)
        for row in product_rows:
            product_groups[str(row[5])].append(row)
        product_breakdown = []
        for name, grouped_rows in product_groups.items():
            totals_product = {
                "sales": round(sum(float(r[6]) for r in grouped_rows), 2),
                "profit": round(sum(float(r[7]) for r in grouped_rows), 2),
                "units": int(sum(float(r[8]) for r in grouped_rows)),
                "source_lines": int(sum(float(r[10]) for r in grouped_rows)),
            }
            product_breakdown.append({
                "subcategory": name,
                **totals_product,
                "profit_margin_percent": (
                    round(100 * totals_product["profit"] / totals_product["sales"], 2)
                    if totals_product["sales"] else None
                ),
            })
        product_breakdown.sort(key=lambda x: x["sales"], reverse=True)
        product_breakdown = product_breakdown[:10]

    monthly = None
    if any(term in q for term in ["month", "monthly", "trend", "season"]):
        month_rows = data.get("monthFacts", [])
        if selected_year is not None:
            month_rows = [r for r in month_rows if int(r[0]) == selected_year]
        monthly_groups = defaultdict(list)
        for row in month_rows:
            monthly_groups[(int(row[0]), str(row[1]))].append(row)
        monthly = []
        def month_sort_key(item):
            (year, month), _ = item
            month_names = {
                name.lower(): number
                for number, name in enumerate(
                    ["", "January", "February", "March", "April", "May", "June",
                     "July", "August", "September", "October", "November", "December"]
                )
                if name
            }
            try:
                month_number = int(month)
            except ValueError:
                month_number = month_names.get(month.lower(), 99)
            return (year, month_number)

        for (year, month), grouped_rows in sorted(monthly_groups.items(), key=month_sort_key):
            month_totals = {
                "sales": round(sum(float(r[6]) for r in grouped_rows), 2),
                "profit": round(sum(float(r[7]) for r in grouped_rows), 2),
                "units": int(sum(float(r[8]) for r in grouped_rows)),
                "source_lines": int(sum(float(r[10]) for r in grouped_rows)),
            }
            monthly.append({"year": year, "month": month, **month_totals})

    return {
        "dataset_period": f"{summary.get('yearStart')}–{summary.get('yearEnd')}",
        "source_sales_lines": summary.get("recordsFromSource", summary.get("records")),
        "dataset_currency": "Not verified by source documentation",
        "selected_year_filter": selected_year,
        "filtered_totals": {
            **totals,
            "profit_margin_percent": _margin(totals),
        },
        "annual_comparison": annual,
        "requested_dimension_breakdown": breakdown,
        "product_subcategory_breakdown": product_breakdown,
        "monthly_trend": monthly,
        "limitations": [
            "The facts dataset contains grouped summaries, not individual transaction rows.",
            "Customer names, order IDs, and individual product names are not present.",
            "A descriptive association does not prove causation.",
        ],
    }
