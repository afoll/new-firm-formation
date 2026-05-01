SERIES = {
    "BABATOTALNSAUS": {
        "name": "Business Applications: Total for All NAICS",
        "short_name": "New Firm Formation",
        "category": "business_dynamics",
        "frequency": "monthly",
        "units": "Number",
        "seasonal_adjustment": "NSA",
    },
}


def get_series(series_id: str) -> dict:
    return SERIES[series_id]
