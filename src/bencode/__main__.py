import click
from . import BencodeType, encode, decode


@click.command()
@click.option("--file", help="File to decode", required=True)
def main(file: str) -> None:
    with open(file, "rb") as in_fh:
        data = in_fh.read()
        print(decode(data))


if __name__ == "__main__":
    main()
