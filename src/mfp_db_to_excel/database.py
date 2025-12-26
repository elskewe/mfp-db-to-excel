import sqlite3
from pathlib import Path
from typing import cast

import numpy as np
import pandas as pd
import pint

ureg = pint.UnitRegistry()
LBS_TO_KG = cast(pint.Quantity, 1 * ureg.lbs).to(ureg.kg).magnitude

NUTRIENTS_MAP = {
    0: "nutrient_calories_kcal",
    1: "nutrient_total_fat_g",
    2: "nutrient_saturated_fat_g",
    7: "nutrient_sodium_mg",
    9: "nutrient_total_carbohydrate_g",
    11: "nutrient_sugars_g",
    12: "nutrient_protein_g"
}


def read_food(path: Path) -> pd.DataFrame:
    con = sqlite3.connect(path)
    data = pd.read_sql(
        """SELECT
               e.id,
               e.food_id,
               n.nutrient_id,
               n.value AS nutrient_value
           FROM food_entries e
           JOIN nutritional_values n ON e.food_id = n.food_id""",
        con
    )

    nutrients = (
        data
        .pivot(index="id", columns="nutrient_id", values="nutrient_value")
        .reset_index()
    )

    entries = pd.read_sql(
        """SELECT
               e.id,
               e.food_id,
               e.entry_date,
               e.quantity,
               p.gram_weight,
               f.description,
               f.brand,
               f.food_grams
           FROM food_entries e
           JOIN foods f ON e.food_id = f.id
           JOIN food_portions p on (e.food_id=p.food_id AND e.weight_index=p.weight_index)""",
        con
    )

    result = entries.merge(nutrients, on="id", how="left").rename(columns=NUTRIENTS_MAP)

    # calculate nutrients for actual quantities
    nutrient_cols = nutrients_columns(result.columns)
    result[nutrient_cols] = result[nutrient_cols].replace(-1, np.nan)  # -1 denotes missing data for this food item
    # The quantity is in some unit which when scaled by `gram_weight` (which is actually the
    # multiplier of this unit from the base serving and not in the unit grams) and then divided by
    # `food_grams` (no idea what this is supposed to be, but it's rather rare that this value is
    # !=1, what a mess) is the same as the nutrients
    result["quantity"] = result["quantity"].mul(result["gram_weight"], axis=0).div(result["food_grams"], axis=0)
    result[nutrient_cols]= result[nutrient_cols].mul(result["quantity"], axis=0)

    return result

def nutrients_columns(columns: pd.Index):
    return [c for c in columns if isinstance(c, str) and c.startswith("nutrient_")]

def read_activities(path: Path) -> pd.DataFrame:
    con = sqlite3.connect(path)
    return pd.read_sql("SELECT entry_date, calories FROM exercise_entries", con)

def read_weight(path: Path) -> pd.DataFrame:
    con = sqlite3.connect(path)
    result = pd.read_sql(
        """SELECT entry_date, value as weight
           FROM measurements m
           INNER JOIN measurement_types t ON m.measurement_type_id = t.position
           WHERE description = 'Weight'""",
        con
    ).set_index("entry_date")

    result["weight"] *= LBS_TO_KG
    result["weight"] = result["weight"].round(2)
    return result
