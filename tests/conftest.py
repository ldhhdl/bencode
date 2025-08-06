import pathlib

import pytest


@pytest.fixture(scope="session")
def data_directory() -> pathlib.Path:
    return pathlib.Path(__file__).parents[0] / "data"


@pytest.fixture(scope="session")
def debian_test_file_encoded(data_directory: pathlib.Path) -> bytes:
    filename = "debian-12.11.0-arm64-DVD-1.iso.torrent"
    with open(data_directory / filename, "rb") as in_fh:
        return in_fh.read()
