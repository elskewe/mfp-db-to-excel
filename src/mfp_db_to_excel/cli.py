from pathlib import Path

import click

from mfp_db_to_excel import database


@click.command(help="Read the MFP DB `db` and writes the converted data to `excel`")
@click.argument("db", type=click.Path(exists=True))
@click.argument("excel", type=click.Path(exists=True))
def cli(db, excel):
    food_data = database.read_food(Path(db))
    aggregated_food_data = food_data.groupby("entry_date", as_index=False)[database.nutrients_columns(food_data.columns)].sum()

    activities_data = database.read_activities(Path(db))
    aggregated_activities_data = activities_data.groupby("entry_date", as_index=False)["calories"].sum()

    weight_data = database.read_weight(Path(db))
