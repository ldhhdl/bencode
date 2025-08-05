from .types import BencodeType


def encode(data: BencodeType) -> bytes:
    if isinstance(data, int):
        output = f"i{data}e"
    elif isinstance(data, str):
        output = f"{len(data)}:" + data
    elif isinstance(data, bytes):
        output = f"{len(data)}:".encode("utf-8") + data
    elif isinstance(data, list):
        content = b"".join(encode(i) for i in data)
        return b"l" + content + b"e"
    elif isinstance(data, dict):
        content = b"".join(encode(k) + encode(v) for k, v in data.items())
        return b"d" + content + b"e"

    if isinstance(output, str):
        output = output.encode("utf-8")
    return output
