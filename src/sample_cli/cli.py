# Copyright (c) 2026

"""Command-line interface for sample-cli."""

from typing import TextIO

import click

DEFAULT_PORT = 8080


@click.command()
@click.help_option("-h", "--help")
@click.option("--verbose", "-v", is_flag=True, help="Enable verbose output.")
@click.option(
    "--input",
    "-i",
    "input_file",
    type=click.File("r"),
    required=True,
    help="Input file to read.",
)
@click.option(
    "--output",
    "-o",
    "output_file",
    type=click.File("w"),
    default="-",
    help="Output file to write (default: stdout).",
)
@click.option(
    "--port",
    "-p",
    type=int,
    default=DEFAULT_PORT,
    help=f"Port to use (default: {DEFAULT_PORT}).",
)
@click.option(
    "--url",
    "-u",
    type=str,
    help="URL string to use.",
)
def main(
    verbose: bool,  # noqa: FBT001
    input_file: TextIO,
    output_file: TextIO,
    port: int,
    url: str | None,
) -> None:
    """Read an input file and write its (uppercased) contents to the output."""
    if verbose:
        click.echo(f"Reading from {input_file.name}", err=True)
    for line in input_file:  # noqa: FURB122
        output_file.write(line.upper())
    if verbose:
        click.echo(f"Wrote to {output_file.name}", err=True)
    if port == DEFAULT_PORT:
        click.echo("port not set")
    if url is not None:
        click.echo(f"url is: {url}")


if __name__ == "__main__":
    main()
