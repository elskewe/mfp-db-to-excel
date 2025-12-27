from pathlib import Path

import pandas as pd


def write(path: Path, data: pd.DataFrame):
    data["net_cals"] = data["nutrient_calories_kcal"] - data["calories"]
    data["dummy"] = 0.0  # dummy column if no  data is needed
    data = data.sort_index(ascending=False)
    data.index = data.index.date  # otherwise the time is written to excel as well
    with pd.ExcelWriter(path, mode="w") as w:
        data[data["nutrient_calories_kcal"].notna()].to_excel(w,
                    sheet_name="Check_In",
                    columns=["weight", "nutrient_calories_kcal", "nutrient_total_carbohydrate_g",
                                "nutrient_total_fat_g", "nutrient_protein_g", "dummy", "nutrient_sodium_mg",
                                "nutrient_sugars_g", "dummy", "net_cals", "calories"],
                    header=False,
                    # these line would be relevant when writing to the original excel file, but that
                    # leads to a file which can't be read by excel for some reason
                    #startrow=2,
                    #startcol=1
        )
