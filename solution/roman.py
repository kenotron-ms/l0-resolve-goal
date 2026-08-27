"""Roman numeral conversion utilities.

Provides two pure functions for converting between integers and Roman numerals.
Supports the standard subtractive notation for values in the range [1, 3999].
"""

from __future__ import annotations

# Descending value → symbol table (includes all subtractive pairs)
_TO_ROMAN_TABLE: list[tuple[int, str]] = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
]

# Mapping from Roman symbol to integer value (for from_roman)
_FROM_ROMAN_MAP: dict[str, int] = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def to_roman(n: int) -> str:
    """Convert a positive integer to its Roman numeral representation.

    Uses standard subtractive notation (e.g. 4 -> 'IV', 9 -> 'IX',
    40 -> 'XL', 90 -> 'XC', 400 -> 'CD', 900 -> 'CM').

    Args:
        n: An integer in the range [1, 3999].

    Returns:
        The Roman numeral string for *n*.

    Raises:
        TypeError: If *n* is not an ``int``.
        ValueError: If *n* is outside the range [1, 3999].
            The error message names the offending value.

    Examples:
        >>> to_roman(1)
        'I'
        >>> to_roman(4)
        'IV'
        >>> to_roman(1994)
        'MCMXCIV'
        >>> to_roman(3999)
        'MMMCMXCIX'
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise ValueError(f"to_roman requires an int, got {n!r}")  # noqa: TRY004
    if n < 1 or n > 3999:
        raise ValueError(f"to_roman requires an integer in [1, 3999], got {n!r}")

    result: list[str] = []
    remainder = n
    for value, symbol in _TO_ROMAN_TABLE:
        while remainder >= value:
            result.append(symbol)
            remainder -= value
    return "".join(result)


def from_roman(s: str) -> int:
    """Convert a Roman numeral string to a positive integer.

    **Case policy:** only uppercase Roman numerals are accepted.
    Lowercase letters (or mixed case) are treated as malformed input
    and raise ``ValueError``.

    The function validates the input by re-encoding the parsed integer
    with :func:`to_roman` and comparing the result to the original
    string.  This rejects all non-standard forms such as ``IIII``,
    ``IC``, ``VV``, and ``XM``.

    Args:
        s: An uppercase Roman numeral string representing a value in
           [1, 3999].

    Returns:
        The integer value of *s*.

    Raises:
        ValueError: If *s* is empty, contains characters that are not
            valid Roman numeral symbols, or is not in canonical
            subtractive form (e.g. ``IIII``, ``IC``, ``VV``, ``XM``).
            The error message names the offending value.

    Examples:
        >>> from_roman('I')
        1
        >>> from_roman('IV')
        4
        >>> from_roman('XLII')
        42
        >>> from_roman('MCMXCIV')
        1994
    """
    if not s:
        raise ValueError(f"from_roman requires a non-empty string, got {s!r}")

    # Validate characters (uppercase only)
    for ch in s:
        if ch not in _FROM_ROMAN_MAP:
            raise ValueError(f"from_roman received invalid Roman numeral string: {s!r}")

    # Left-to-right scan with subtractive handling
    total = 0
    prev_value = 0
    for ch in reversed(s):
        current_value = _FROM_ROMAN_MAP[ch]
        if current_value < prev_value:
            total -= current_value
        else:
            total += current_value
        prev_value = current_value

    # Canonical re-encode check: rejects IIII, IC, VV, XM, etc.
    if total < 1 or total > 3999 or to_roman(total) != s:
        raise ValueError(f"from_roman received non-standard Roman numeral: {s!r}")

    return total
