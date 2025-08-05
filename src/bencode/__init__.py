import click

BencodeType = int | bytes | list["BencodeType"] | dict["BencodeType", "BencodeType"]

END_INDICATOR = 101  # 'e'


@click.command()
@click.option("--file", help="File to decode", required=True)
def main(file: str) -> None:
    with open(file, "rb") as in_fh:
        data = in_fh.read()
        print(decode(data))


def encode(data: BencodeType) -> bytes:
    if isinstance(data, int):
        output = f"i{data}e"
    elif isinstance(data, str):
        output = f"{len(data)}:{data}"
    elif isinstance(data, list):
        output = f"l{''.join(encode(i) for i in data)}e"
    elif isinstance(data, dict):
        output = f"d{''.join(encode(k) + encode(v) for k, v in data.items())}e"
    return output.encode("utf-8")


def decode_int(data: bytes) -> tuple[int, bytes]:
    finish = data.index(b"e")
    return int(data[1:finish]), data[finish + 1 :]


def decode_list(data: bytes) -> tuple[list[BencodeType], bytes]:
    output = []
    data = data[1:]
    while data[0] != END_INDICATOR:
        decoder_function = get_decoder_function(data[0])
        value, data = decoder_function(data)
        output.append(value)
    return output, data[1:]


def decode_dict(data: bytes) -> tuple[dict[BencodeType, BencodeType], str]:
    output = {}
    data = data[1:]
    while data[0] != END_INDICATOR:
        decoder_function = get_decoder_function(data[0])
        key, data = decoder_function(data)
        decoder_function = get_decoder_function(data[0])
        value, data = decoder_function(data)
        output[key] = value
    return output, data[1:]


def decode_bytes(data: str) -> tuple[str, str]:
    len_finish = data.index(b":")
    value_length = int(data[:len_finish])
    return data[len_finish + 1 : len_finish + 1 + value_length], data[
        len_finish + value_length + 1 :
    ]


def get_decoder_function(marker: bytes):
    ascii_marker = chr(marker)
    DECODING_MAPPING = {"i": decode_int, "l": decode_list, "d": decode_dict}
    decoder = DECODING_MAPPING.get(ascii_marker, decode_bytes)
    return decoder


def decode(data: bytes) -> BencodeType:
    if not data:
        return b""

    decoder_function = get_decoder_function(data[0])
    value, data = decoder_function(data)
    assert data == b""
    return value


if __name__ == "__main__":
    main()
