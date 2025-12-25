import sqlite3
from pathlib import Path

import pandas as pd


def read(path: Path) -> pd.DataFrame:
    con = sqlite3.connect(path)
    data = pd.read_sql(
        """SELECT e.id, e.food_id, f.description, f.brand, f.food_grams, n.nutrient_id, n.value as nutrient_value
           FROM food_entries e INNER JOIN nutritional_values n ON e.food_id=n.food_id
           INNER JOIN foods f ON e.food_id==f.id""",
           con
        )
    con.close()

    return data