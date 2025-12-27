from pathlib import Path

import click

from mfp_db_to_excel import database, process, excel as exc


@click.command(help="Read the MFP DB `db` and writes the converted data to `excel`")
@click.argument("db", type=click.Path(exists=True))
@click.argument("excel", type=click.Path())
def cli(db, excel):
    food_data = database.read_food(Path(db))
    aggregated_food_data = food_data.groupby("entry_date")[database.nutrients_columns(food_data.columns)].sum()

    activities_data = database.read_activities(Path(db))
    aggregated_activities_data = activities_data.groupby("entry_date")[["calories"]].sum()

    weight_data = database.read_weight(Path(db))

    merged_data = process.merge_data(aggregated_food_data, aggregated_activities_data, weight_data)
    merged_data = process.interpolate_weight(merged_data)

    exc.write(Path(excel), merged_data)
