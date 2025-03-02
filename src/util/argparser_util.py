def parse_key_value_pairs(arg: str, sep) -> dict:
    args = None
    if arg:
        args = dict(map(lambda s: s.split(sep), arg))

    return args
