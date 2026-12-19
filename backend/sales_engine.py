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


def _division_diagnostic(data, division, requested_years, question):
    """Historical and peer comparisons calculated from public grouped data only."""
    all_facts = data.get("facts", [])
    division_rows = [r for r in all_facts if str(r[3]).casefold() == division.casefold()]
    years = sorted({int(r[0]) for r in division_rows})
    if not years:
        return None

    def metrics(rows):
        values = _sum_rows(rows)
        values["profit_margin_percent"] = _margin(values)
        values["sales_per_unit"] = round(values["sales"] / values["units"], 2) if values["units"] else None
        return values

    annual = [{"year": y, **metrics([r for r in division_rows if int(r[0]) == y])} for y in years]
    full_period_rank = _group(all_facts, 3, "division")
    result = {
        "division": division,
        "all_recorded_years_rank_by_sales": next((i + 1 for i, r in enumerate(full_period_rank) if r["division"] == division), None),
        "division_count": len(full_period_rank),
        "annual_history": annual,
        "all_recorded_years_category_profitability": _group(division_rows, 2, "category"),
        "all_recorded_years_district_profitability": _group(division_rows, 4, "district"),
        "all_recorded_years_total": metrics(division_rows),
        "notes": [
            "Sales position among divisions and a decline versus a past year are different comparisons.",
            "Sales per unit equals recorded sales divided by quantity; it is not an isolated price measure.",
            "Grouped records do not supply individual items, order IDs, or transaction-level profit-loss counts.",
        ],
    }
    low_sales = bool(re.search(r"\b(sales|revenue|turnover)\b", question, re.I) and re.search(r"\b(low|lower|weak|declin\w*|fall\w*|fell|drop\w*|decreas\w*)\b", question, re.I))
    chosen = sorted(set(requested_years))
    if chosen and any(y not in years for y in chosen):
        result["comparison_unavailable"] = "One or more requested years have no recorded division data."
        return result
    end = chosen[-1] if chosen else years[-1]
    start = chosen[0] if len(chosen) >= 2 else years[0] if not chosen and low_sales else end - 1
    if start >= end or start not in years:
        result["comparison_unavailable"] = "No comparable earlier year is recorded."
        return result
    month_rows = [r for r in data.get("monthFacts", []) if str(r[4]).casefold() == division.casefold() and int(r[0]) in (start, end)]
    common_months = sorted({str(r[1]) for r in month_rows if int(r[0]) == start} & {str(r[1]) for r in month_rows if int(r[0]) == end})
    if not common_months:
        result["comparison_unavailable"] = "No overlapping reported months in the two years."
        return result
    earlier = [r for r in month_rows if int(r[0]) == start and str(r[1]) in common_months]
    later = [r for r in month_rows if int(r[0]) == end and str(r[1]) in common_months]
    a, b = metrics(earlier), metrics(later)
    change = b["sales"] - a["sales"]
    pchange = b["profit"] - a["profit"]
    comparison = {
        "baseline_year": start, "comparison_year": end,
        "matched_month_count": len(common_months),
        "baseline": a, "current": b,
        "sales_change": round(change, 2),
        "sales_change_percent": round(change / a["sales"] * 100, 2) if a["sales"] > 0 else None,
        "units_change_percent": round((b["units"] / a["units"] - 1) * 100, 2) if a["units"] else None,
        "profit_change": round(pchange, 2),
        "profit_change_percent": round(pchange / a["profit"] * 100, 2) if a["profit"] > 0 else None,
    }
    if a["units"] and b["units"]:
        va, vb = a["sales"] / a["units"], b["sales"] / b["units"]
        comparison["sales_volume_effect"] = round((b["units"] - a["units"]) * va, 2)
        comparison["sales_realized_value_mix_effect"] = round(b["units"] * (vb - va), 2)
        comparison["sales_per_unit_change_percent"] = round((vb / va - 1) * 100, 2) if va else None
    if a["sales"] and b["sales"]:
        ma, mb = a["profit"] / a["sales"], b["profit"] / b["sales"]
        comparison["margin_change_percentage_points"] = round((mb - ma) * 100, 2)
        comparison["profit_sales_scale_effect"] = round(change * ma, 2)
        comparison["profit_margin_effect"] = round(b["sales"] * (mb-ma), 2)

    def contributions(rows, key, label):
        before, after = defaultdict(float), defaultdict(float)
        for row in rows:
            target = before if int(row[0]) == start else after
            target[str(row[key])] += float(row[6])
        return sorted(
            [{label: name, "sales_change": round(after[name] - before[name], 2)}
             for name in before.keys() | after.keys()], key=lambda r: r["sales_change"]
        )

    matched = earlier + later
    comparison["category_sales_changes"] = contributions(matched, 3, "category")
    if len(common_months) == 12:
        products = [r for r in data.get("productFacts", []) if str(r[3]).casefold() == division.casefold() and int(r[0]) in (start, end)]
        comparison["product_subcategory_sales_changes"] = contributions(products, 5, "subcategory")
    result["historical_comparison"] = comparison
    return result


def build_analysis_context(data, question):
    facts = data.get("facts", [])
    q = question.lower()

    requested_years = sorted({int(y) for y in re.findall(r"\b20\d{2}\b", q)})
    selected_year = requested_years[0] if len(requested_years) == 1 else None
    divisions = sorted({str(r[3]) for r in facts})
    named_divisions = [d for d in divisions if re.search(r"(?<!\w)" + re.escape(d.casefold()) + r"(?!\w)", q)]
    selected_divisions = set(named_divisions)
    base_rows = [r for r in facts if not selected_divisions or str(r[3]) in selected_divisions]
    rows = [r for r in base_rows if not requested_years or int(r[0]) in requested_years]

    totals = _sum_rows(rows)
    summary = data.get("summary", {})

    years = sorted({int(r[0]) for r in facts})
    annual = []
    for year in years:
        year_rows = [r for r in base_rows if int(r[0]) == year]
        if not year_rows:
            continue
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
        product_rows = [r for r in product_rows if (not requested_years or int(r[0]) in requested_years) and (not selected_divisions or str(r[3]) in selected_divisions)]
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
        month_rows = [r for r in month_rows if (not requested_years or int(r[0]) in requested_years) and (not selected_divisions or str(r[4]) in selected_divisions)]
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
        "selected_years_filter": requested_years,
        "selected_divisions_filter": named_divisions,
        "division_diagnostic": _division_diagnostic(data, named_divisions[0], requested_years, q) if len(named_divisions) == 1 else None,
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
