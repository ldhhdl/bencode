
BencodeType = int | str | list["BencodeType"] | dict["BencodeType", "BencodeType"]


def main() -> None:
    assert (
        encode({"meaning": 42, "wiki": "bencode"}) == "d7:meaningi42e4:wiki7:bencodee"
    )


def encode(data: BencodeType) -> str:
    if isinstance(data, int):
        return f"i{data}e"
    elif isinstance(data, str):
        return f"{len(data)}:{data}"
    elif isinstance(data, list):
        return f"l{''.join(encode(i) for i in data)}e"
    elif isinstance(data, dict):
        return f"d{''.join(encode(k) + encode(v) for k, v in data.items())}e"


if __name__ == "__main__":
    main()
