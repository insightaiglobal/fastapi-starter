from typing import Iterable, List
from sqlalchemy import ColumnElement
from app.utils.constants import NULL_VALUE


def build_model_conditions(
    model, filter, fields: Iterable[str]
) -> List[ColumnElement[bool]]:
    conds: List[ColumnElement[bool]] = []
    for name in fields:
        value = getattr(filter, name, None)
        if value is None:
            continue
        if value == "":
            continue
        col = getattr(model, name)
        if value == NULL_VALUE:
            conds.append(col.is_(None))
        else:
            conds.append(col == value)
    return conds
