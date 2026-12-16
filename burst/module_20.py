def percentile(values, p):
    if not values:
        raise ValueError("values is empty")
    ordered = sorted(values)
    k = max(0, min(len(ordered) - 1, round(p / 100 * (len(ordered) - 1))))
    return ordered[k]


def slugify(text, sep="-"):
    import re
    words = re.findall(r"[a-z0-9]+", text.lower())
    return sep.join(words)
