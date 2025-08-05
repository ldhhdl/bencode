from .types import BencodeType 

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
