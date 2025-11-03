from typing import Any, Dict

from sqlalchemy import Column


# Available filter operators (similar to Django-style filtering)
OPERATORS = {
    "exact": lambda col, val: col == val,
    "iexact": lambda col, val: col.ilike(val),
    "contains": lambda col, val: col.contains(val),
    "icontains": lambda col, val: col.ilike(f"%{val}%"),
    "startswith": lambda col, val: col.startswith(val),
    "istartswith": lambda col, val: col.ilike(f"{val}%"),
    "endswith": lambda col, val: col.endswith(val),
    "iendswith": lambda col, val: col.ilike(f"%{val}"),
    "gt": lambda col, val: col > val,
    "gte": lambda col, val: col >= val,
    "lt": lambda col, val: col < val,
    "lte": lambda col, val: col <= val,
    "in": lambda col, val: col.in_(val if isinstance(val, (list, tuple, set)) else [val]),
    "ne": lambda col, val: col != val,
}


def apply_filters(model, filters: Dict[str, Any]):
    """
    Dynamically builds SQLAlchemy filter expressions based on a dictionary of filters.

    Each filter key can include a double underscore "__" to specify an operator,
    similar to Django ORM syntax. For example:
        {
            "email__icontains": "gmail",
            "age__gte": 18,
            "is_active": True
        }

    This function will return a list of SQLAlchemy expressions that can be passed to:
        select(User).where(*expressions)

    Args:
        model: The SQLAlchemy model class to apply filters to.
        filters (dict): A dictionary of field lookups and their values.

    Returns:
        list: A list of SQLAlchemy filter expressions.
    """
    expressions = []
    for param, value in filters.items():
        if "__" in param:
            field_name, op = param.split("__", 1)
        else:
            field_name, op = param, "exact"

        column: Column = getattr(model, field_name, None)
        if column is not None and op in OPERATORS:
            expressions.append(OPERATORS[op](column, value))
    return expressions
