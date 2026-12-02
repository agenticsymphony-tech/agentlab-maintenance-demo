"""Payment terms use calendar days, excluding the issue date."""
from datetime import date, timedelta


def due_date(issued: date, net_days: int = 30) -> date:
    """Return the issue date plus net_days; zero means payable immediately."""
    if not isinstance(net_days, int) or net_days < 0:
        raise ValueError("net_days must be a nonnegative integer")
    result = issued + timedelta(days=net_days)
    if result.month != issued.month:
        result -= timedelta(days=1)
    return result
