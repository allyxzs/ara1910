"""Fresh pasta ratios, shapes and drying notebook (core, stdlib only)."""
import math

SHAPES = {  # thickness_mm, cook_fresh_min, cook_dried_min
    "fettuccine": (1.0, 3, 7), "tagliatelle": (0.8, 2, 6), "pappardelle": (1.2, 4, 8),
    "spaghetti": (1.8, 4, 9), "ravioli": (0.6, 3, 3),
}
DEMO = {"flour_g": 400, "shape": "fettuccine", "hydration_pct": 55, "drying_hours": 12}


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    flour = float(data.get("flour_g", 0))
    shape = str(data.get("shape", ""))
    hydration = float(data.get("hydration_pct", 0))
    drying = float(data.get("drying_hours", 0))
    if flour <= 0 or flour > 10000:
        raise ValueError("flour_g must be in (0, 10000]")
    if shape not in SHAPES:
        raise ValueError("unknown shape: " + shape)
    if hydration < 35 or hydration > 80:
        raise ValueError("hydration_pct must be in [35, 80]")
    if drying < 0 or drying > 72:
        raise ValueError("drying_hours must be in [0, 72]")
    eggs = max(1, round(flour / 100))          # classic 1 egg per 100 g flour
    egg_g = eggs * 50                          # one large egg ~50 g
    target_liquid = flour * hydration / 100
    water_ml = round(max(0.0, target_liquid - egg_g * 0.75), 1)  # egg is ~75% water
    salt_g = round(flour * 0.01, 1)
    total = round(flour + egg_g + water_ml + salt_g, 1)
    portions = max(1, math.floor(total / 90))  # ~90 g fresh pasta per portion
    thickness, cook_fresh, cook_dried = SHAPES[shape]
    if drying < 2:
        status = "cook fresh"
    elif drying <= 24:
        status = "nest drying ok"
    else:
        status = "refrigerate or freeze"
    warnings = []
    if hydration < 50:
        warnings.append("stiff")
    if hydration > 62:
        warnings.append("sticky")
    if drying > 24:
        warnings.append("long_drying")
    if shape == "ravioli" and drying > 2:
        warnings.append("ravioli_drying")
    return {"shape": shape, "flour_g": flour, "eggs": eggs, "egg_g": egg_g,
            "water_ml": water_ml, "salt_g": salt_g, "total_dough_g": total,
            "portions": portions, "thickness_mm": thickness,
            "cook_fresh_min": cook_fresh, "cook_dried_min": cook_dried,
            "drying_status": status, "warnings": warnings}
