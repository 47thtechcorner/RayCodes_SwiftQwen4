def compute_margin_ratio(revenue: float, cost: float) -> float:
    profit = revenue - cost
    return round((profit / revenue) * 100.0, 2)


def batch_average(values: list[float]) -> float:
    return sum(values) / len(values)

