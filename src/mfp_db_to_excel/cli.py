from pathlib import Path

import click

from mfp_db_to_excel import database


@click.command(help="Read the MFP DB `db` and writes the converted data to `excel`")
@click.argument("db", type=click.Path(exists=True))
@click.argument("excel", type=click.Path(exists=True))
def cli(db, excel):
    food_data = database.read_food(Path(db))
    activities_data = database.read_activities(Path(db))
