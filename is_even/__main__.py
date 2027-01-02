import typer

from . import is_even


def main(numbers: list[int], verbose: bool = typer.Option(False, "--verbose", "-v")):
    for number in numbers:
        result = is_even(number)
        typer.echo(f"{number} is {'even' if result else 'odd'}." if verbose else result)


def cli():
    typer.run(main)


if __name__ == "__main__":
    cli()
