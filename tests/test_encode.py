import pytest

from bencode import encode


@pytest.mark.parametrize(
    ("input_integer", "expected_output"),
    [
        pytest.param(12345, b"i12345e", id="positive integer"),
        pytest.param(-102, b"i-102e", id="negative integer"),
    ],
)
def test_encode_integer(input_integer, expected_output):
    assert encode(input_integer) == expected_output


@pytest.mark.parametrize(
    ("input_string", "expected_output"),
    [
        pytest.param("something", b"9:something", id="ascii"),
        pytest.param(b"something", b"9:something", id="ascii bytes"),
        pytest.param(b"some\x9fthing", b"10:some\x9fthing", id="bytes"),
    ],
)
def test_encode_string(input_string, expected_output):
    assert encode(input_string) == expected_output


@pytest.mark.parametrize(
    ("input_list", "expected_output"),
    [
        pytest.param([], b"le", id="empty list"),
        pytest.param([1, 2, 3], b"li1ei2ei3ee", id="integers"),
        pytest.param(["a", "bc", "def"], b"l1:a2:bc3:defe", id="strings"),
        pytest.param(["a", 10, "def"], b"l1:ai10e3:defe", id="string/integer mix"),
    ],
)
def test_encode_list(input_list, expected_output):
    assert encode(input_list) == expected_output

@pytest.mark.parametrize(
    ("input_dict", "expected_output"),
    [
        pytest.param({}, b"de", id="empty dictionary"),
    ],
)
def test_encode_dict(input_dict, expected_output):
    assert encode(input_dict) == expected_output
