import sqlite3
from pathlib import Path

import pandas as pd


def read(path: Path) -> pd.DataFrame:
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
               f.description,
               f.brand,
               f.food_grams
           FROM food_entries e
           JOIN foods f ON e.food_id = f.id""",
        con
    )

    result = entries.merge(nutrients, on="id", how="left")

    return result