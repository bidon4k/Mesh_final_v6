
from datetime import date
from decimal import Decimal


def clean(value):
    if isinstance(value, Decimal):
        return float(value)

    if isinstance(value, date):
        return value.isoformat()

    if hasattr(value, "model_dump"):
        return clean(value.model_dump(mode="python"))

    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}

    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]

    if hasattr(value, "value"):
        return value.value

    return value


def prepare_marks(items):
    return [clean(x) for x in items]


def prepare_homework(items):
    return [clean(x) for x in items]


def prepare_schedule(items):
    return [clean(x) for x in items]
