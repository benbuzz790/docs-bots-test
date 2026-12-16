def moving_average(values, window=3):
    if window < 1 or window > len(values):
        return []
    return [sum(values[i:i + window]) / window for i in range(len(values) - window + 1)]


def merge_settings(defaults, overrides):
    merged = dict(defaults)
    for key, value in overrides.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = merge_settings(merged[key], value)
        else:
            merged[key] = value
    return merged
