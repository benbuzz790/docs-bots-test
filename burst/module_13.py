def slugify(text, sep="-"):
    import re
    words = re.findall(r"[a-z0-9]+", text.lower())
    return sep.join(words)


def parse_duration(text):
    units = {"s": 1, "m": 60, "h": 3600}
    if not text or text[-1] not in units:
        raise ValueError(f"bad duration: {text!r}")
    return int(text[:-1]) * units[text[-1]]
