"""Pytest suite for :mod:`solution.roman` (AC-11).

Proves every behavioural acceptance criterion of the module built in task_01:
the exhaustive 1..3999 round-trip, subtractive forms, known values in both
directions, boundaries, the invalid-input battery for both functions (including
the decisive ``True``/``False`` bool trap), and the case-insensitive policy.
"""

from __future__ import annotations

import pytest
from solution.roman import from_roman, to_roman

# --------------------------------------------------------------------------- #
# 1. Exhaustive round-trip over the full supported range [1, 3999] (AC-4).     #
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize("n", range(1, 4000))
def test_round_trip_exhaustive(n: int) -> None:
    assert from_roman(to_roman(n)) == n


# --------------------------------------------------------------------------- #
# 2. Subtractive forms are emitted and read in both directions (AC-2).        #
# --------------------------------------------------------------------------- #

SUBTRACTIVE = [
    (4, "IV"),
    (9, "IX"),
    (40, "XL"),
    (90, "XC"),
    (400, "CD"),
    (900, "CM"),
]


@pytest.mark.parametrize(("value", "symbol"), SUBTRACTIVE)
def test_subtractive_to_roman(value: int, symbol: str) -> None:
    assert to_roman(value) == symbol


@pytest.mark.parametrize(("value", "symbol"), SUBTRACTIVE)
def test_subtractive_from_roman(value: int, symbol: str) -> None:
    assert from_roman(symbol) == value


# --------------------------------------------------------------------------- #
# 3. Known values, both directions (AC-2, AC-3).                              #
# --------------------------------------------------------------------------- #

KNOWN_VALUES = [
    (1, "I"),
    (3, "III"),
    (58, "LVIII"),
    (444, "CDXLIV"),
    (1984, "MCMLXXXIV"),
    (2999, "MMCMXCIX"),
    (3999, "MMMCMXCIX"),
]


@pytest.mark.parametrize(("value", "symbol"), KNOWN_VALUES)
def test_known_to_roman(value: int, symbol: str) -> None:
    assert to_roman(value) == symbol


@pytest.mark.parametrize(("value", "symbol"), KNOWN_VALUES)
def test_known_from_roman(value: int, symbol: str) -> None:
    assert from_roman(symbol) == value


# --------------------------------------------------------------------------- #
# 4. Boundary values (AC-13).                                                 #
# --------------------------------------------------------------------------- #


def test_boundary_low() -> None:
    assert to_roman(1) == "I"
    assert from_roman("I") == 1
    assert from_roman(to_roman(1)) == 1


def test_boundary_high() -> None:
    assert to_roman(3999) == "MMMCMXCIX"
    assert from_roman("MMMCMXCIX") == 3999
    assert from_roman(to_roman(3999)) == 3999


# --------------------------------------------------------------------------- #
# 5. `to_roman` invalid input raises ValueError (AC-5).                       #
#    True/False MUST raise (bool trap).                                       #
# --------------------------------------------------------------------------- #

TO_ROMAN_INVALID = [
    0,
    -1,
    -3999,
    4000,
    10000,
    True,
    False,
    3.0,
    3.5,
    "14",
    None,
    [1],
]


@pytest.mark.parametrize("bad", TO_ROMAN_INVALID)
def test_to_roman_invalid_raises_value_error(bad: object) -> None:
    with pytest.raises(ValueError):
        to_roman(bad)  # type: ignore[arg-type]


@pytest.mark.parametrize("bad", [True, False])
def test_to_roman_bool_trap_raises(bad: bool) -> None:
    # Pins the bool-first guard: without it, isinstance(True, int) is True and
    # to_roman(True) would wrongly return "I".
    with pytest.raises(ValueError):
        to_roman(bad)  # type: ignore[arg-type]


def test_to_roman_message_contains_offending_value() -> None:
    with pytest.raises(ValueError) as excinfo:
        to_roman(4000)
    assert "4000" in str(excinfo.value)


# --------------------------------------------------------------------------- #
# 6. `from_roman` invalid input raises ValueError (AC-6).                     #
# --------------------------------------------------------------------------- #

FROM_ROMAN_INVALID = [
    "",
    " ",
    "\t",
    "IIII",
    "IC",
    "VV",
    "XM",
    "VX",
    "MMMM",
    "VIV",
    "IVIV",
    "X IV",
    "\u2169\u2163",  # U+2169 ROMAN NUMERAL TEN, U+2163 ROMAN NUMERAL FOUR
    "14",
    None,
    14,
    b"XIV",
]


@pytest.mark.parametrize("bad", FROM_ROMAN_INVALID)
def test_from_roman_invalid_raises_value_error(bad: object) -> None:
    with pytest.raises(ValueError):
        from_roman(bad)  # type: ignore[arg-type]


# --------------------------------------------------------------------------- #
# 7. Case policy: case-insensitive (AC-7).                                    #
# --------------------------------------------------------------------------- #


def test_case_insensitive_lowercase() -> None:
    assert from_roman("xiv") == 14
    assert from_roman("mmmcmxcix") == 3999


def test_case_insensitive_mixed() -> None:
    assert from_roman("McMlXxXiV") == 1984


# --------------------------------------------------------------------------- #
# 8. Optional hypothesis property test for the round-trip (skipped if absent).#
# --------------------------------------------------------------------------- #


def test_round_trip_property() -> None:
    hypothesis = pytest.importorskip("hypothesis")
    given = hypothesis.given
    strategies = hypothesis.strategies

    @given(strategies.integers(min_value=1, max_value=3999))
    def _check(n: int) -> None:
        assert from_roman(to_roman(n)) == n

    _check()
