def parse_key_value_pairs(arg: str, sep) -> dict:
    args = None
    if arg:
        args = dict(map(lamda s: s.split(sep), arg))

    return args
