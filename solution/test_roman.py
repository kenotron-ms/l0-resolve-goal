"""Test suite for solution/roman.py.

Covers:
- Round-trip identity sweep for all n in [1, 3999]
- Representative subtractive notation cases
- Invalid input table for both to_roman and from_roman
"""

import pytest

from solution.roman import from_roman, to_roman

# ---------------------------------------------------------------------------
# 1. Round-trip identity sweep
# ---------------------------------------------------------------------------


class TestRoundTrip:
    """from_roman(to_roman(n)) == n for every n in [1, 3999]."""

    def test_exhaustive_sweep(self) -> None:
        for n in range(1, 4000):
            roman = to_roman(n)
            recovered = from_roman(roman)
            assert recovered == n, (
                f"Round-trip failed for n={n}: "
                f"to_roman -> {roman!r}, from_roman -> {recovered}"
            )


# ---------------------------------------------------------------------------
# 2. Subtractive notation representative cases
# ---------------------------------------------------------------------------


class TestSubtractiveNotation:
    @pytest.mark.parametrize(
        "n, expected",
        [
            (4, "IV"),
            (9, "IX"),
            (40, "XL"),
            (90, "XC"),
            (400, "CD"),
            (900, "CM"),
            (1994, "MCMXCIV"),
            (3999, "MMMCMXCIX"),
            (14, "XIV"),
            (58, "LVIII"),
        ],
    )
    def test_to_roman(self, n: int, expected: str) -> None:
        assert to_roman(n) == expected

    @pytest.mark.parametrize(
        "s, expected",
        [
            ("IV", 4),
            ("IX", 9),
            ("XL", 40),
            ("XC", 90),
            ("CD", 400),
            ("CM", 900),
            ("XLII", 42),
            ("MCMXCIV", 1994),
            ("MMMCMXCIX", 3999),
        ],
    )
    def test_from_roman(self, s: str, expected: int) -> None:
        assert from_roman(s) == expected


# ---------------------------------------------------------------------------
# 3. Invalid inputs raise ValueError
# ---------------------------------------------------------------------------


class TestToRomanInvalid:
    @pytest.mark.parametrize(
        "bad",
        [
            0,
            -1,
            4000,
            10000,
            1.5,
            "IV",
            None,
            True,
            False,
        ],
    )
    def test_raises_value_error(self, bad: object) -> None:
        with pytest.raises(ValueError) as exc_info:
            to_roman(bad)  # type: ignore[arg-type]
        # Error message must name the offending value
        assert repr(bad) in str(exc_info.value) or str(bad) in str(exc_info.value)


class TestFromRomanInvalid:
    @pytest.mark.parametrize(
        "bad",
        [
            "",  # empty
            "IIII",  # non-standard repetition
            "IC",  # invalid subtractive pair
            "VV",  # repeated non-repeatable symbol
            "XM",  # invalid subtractive pair
            "MMMM",  # exceeds 3999
            "ABC",  # not Roman characters
            "iv",  # lowercase (uppercase-only policy)
            "Iv",  # mixed case
            "IIIII",  # too many I's
            "VX",  # non-standard subtractive
            "LC",  # non-standard subtractive
            "DM",  # non-standard subtractive
        ],
    )
    def test_raises_value_error(self, bad: str) -> None:
        with pytest.raises(ValueError) as exc_info:
            from_roman(bad)
        # Error message must name the offending value
        assert repr(bad) in str(exc_info.value) or bad in str(exc_info.value)
