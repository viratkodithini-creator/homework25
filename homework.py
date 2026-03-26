from collections import Counter
from typing import Any, Mapping


def count_value_frequency(data: Mapping[Any, Any], value: Any) -> int:
    """
    Count how many times a value appears in a dictionary.

    Args:
        data: A dictionary-like object (Mapping).
        value: The value to count.

    Returns:
        int: Frequency of the value in the dictionary.
    """
    if data is None:
        raise ValueError("Input data cannot be None")

    return Counter(data.values()).get(value, 0)