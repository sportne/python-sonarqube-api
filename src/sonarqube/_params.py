from typing import Any


def web_params(**fields: Any) -> dict[str, Any]:
    """Build query or form fields while preserving meaningful false and zero values."""
    return {key: value for key, value in fields.items() if value is not None}
