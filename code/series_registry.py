SERIES = {
    "BABATOTALNSAUS": {
        "name": "Business Applications: Total for All NAICS",
        "short_name": "Total business applications",
        "category": "business_dynamics",
        "frequency": "monthly",
        "units": "Number",
        "seasonal_adjustment": "NSA",
    },
    "BAHBATOTALNSAUS": {
        "name": "Business Applications: High-Propensity Business Applications",
        "short_name": "High-propensity applications",
        "category": "business_dynamics",
        "frequency": "monthly",
        "units": "Number",
        "seasonal_adjustment": "NSA",
        "note": (
            "Subset of total applications with characteristics suggesting "
            "the entity will become a payroll-employing business."
        ),
    },
}


def get_series(series_id: str) -> dict:
    return SERIES[series_id]
