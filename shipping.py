from dataclasses import dataclass

ZONE_MULTIPLIERS = {"domestic": 1.0, "regional": 1.6, "international": 3.2}


@dataclass
class Parcel:
    weight_kg: float
    length_cm: float
    width_cm: float
    height_cm: float

    def volumetric_weight(self) -> float:
        return self.length_cm * self.width_cm * self.height_cm / 5000

    def billable_weight(self) -> float:
        return max(self.weight_kg, self.volumetric_weight())


def quote_rate(parcel: Parcel, zone: str, express: bool = False) -> float:
    if zone not in ZONE_MULTIPLIERS:
        raise ValueError(f"unknown zone: {zone}")
    base = 4.50 + 1.20 * parcel.billable_weight()
    rate = base * ZONE_MULTIPLIERS[zone]
    return round(rate * (1.75 if express else 1.0), 2)


def cheapest_zone(parcel: Parcel, zones: list[str]) -> str:
    return min(zones, key=lambda z: quote_rate(parcel, z))
