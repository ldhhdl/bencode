from bencode import encode

@pytest.mark.parametrize(('input_list', 'expected_output'), [pytest.param([], '[]', id='empty list'),])
def test_encode_list(input_list, expected_output):
    assert encode(input_list) == expected_output
