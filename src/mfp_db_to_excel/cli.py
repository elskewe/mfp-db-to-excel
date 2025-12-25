import click


@click.command(help="Read the MFP DB `db` and writes the converted data to `excel`")
@click.argument("db", type=click.Path(exists=True))
@click.argument("excel", type=click.Path(exists=True))
def cli(db, excel):
    """Prints a greeting."""
    click.echo(f"{db.name} to {excel.name}")
