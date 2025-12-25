import click


@click.command(help="Read the MFP DB `db` and writes the converted data to `excel`")
@click.argument("db", type=click.File("rb"))
@click.argument("excel", type=click.File("wb"))
def cli(db, excel):
    """Prints a greeting."""
    click.echo(f"{db.name} to {excel.name}")
