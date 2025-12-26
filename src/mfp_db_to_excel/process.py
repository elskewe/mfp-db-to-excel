import pandas as pd


def merge_data(food: pd.DataFrame, activities: pd.DataFrame, weight: pd.DataFrame) -> pd.DataFrame:
    """Merges the inputs into a single dataframe with one row per day.
    """
    result = pd.merge(food, activities, how="outer", on="entry_date").merge(weight, how="outer", on="entry_date")
    result.index = pd.DatetimeIndex(result.index)
    return result

def interpolate_weight(data: pd.DataFrame) -> pd.DataFrame:
    data["weight"] = data["weight"].interpolate(method="time")
    return data
