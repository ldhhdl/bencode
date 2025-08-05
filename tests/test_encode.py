import pytest

from bencode import encode


@pytest.mark.parametrize(
    ("input_list", "expected_output"),
    [
        pytest.param([], b"le", id="empty list"),
        pytest.param([1, 2, 3], b"li1ei2ei3ee", id="integers"),
    ],
)
def test_encode_list(input_list, expected_output):
    assert encode(input_list) == expected_output
