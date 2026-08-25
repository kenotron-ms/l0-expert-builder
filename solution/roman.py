"""Integer <-> Roman numeral conversion (standard subtractive form, 1..3999).

This module exposes two pure public functions:

- ``to_roman(n)``  -- encode an int in [1, 3999] to its canonical Roman numeral.
- ``from_roman(s)`` -- decode a canonical Roman numeral (case-insensitive) to int.

``to_roman`` is the single source of truth for the grammar: ``from_roman``
validates by re-encoding the leniently-summed candidate and requiring an exact
round-trip, so the recognizer can never drift from the emitter.

No I/O, no network, no filesystem, no mutable module-level state -- pure stdlib.
"""

from __future__ import annotations

# Immutable, descending-ordered (value, symbol) table containing the six
# subtractive pairs (CM, CD, XC, XL, IX, IV). A greedy loop over this table
# emits the canonical standard form for every 1..3999. A tuple, not a list,
# so the module stays pure (no mutable global state).
_ROMAN_TABLE: tuple[tuple[int, str], ...] = (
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
)

# Single-symbol values used by from_roman's lenient sum.
_VALUES: dict[str, int] = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def to_roman(n: int) -> str:
    """Return the canonical standard Roman numeral for 1 <= n <= 3999.

    Uses subtractive notation (4->IV, 9->IX, 40->XL, 90->XC, 400->CD, 900->CM).

    Raises:
        ValueError: if ``n`` is a bool, is not an ``int``, or is outside
            [1, 3999]. The message names the offending value. The guard order is
            load-bearing (bool -> non-int -> range): ``isinstance(True, int)`` is
            ``True``, so the bool check must come first or ``to_roman(True)``
            would wrongly return ``'I'``.
    """
    if isinstance(n, bool):
        raise ValueError(f"n must be an int in [1, 3999], got bool {n!r}")  # noqa: TRY004
    if not isinstance(n, int):
        raise ValueError(f"n must be an int in [1, 3999], got {type(n).__name__} {n!r}")  # noqa: TRY004
    if n < 1 or n > 3999:
        raise ValueError(f"n must be in [1, 3999], got {n}")

    out: list[str] = []
    remaining = n
    for value, symbol in _ROMAN_TABLE:
        count, remaining = divmod(remaining, value)
        out.append(symbol * count)
    return "".join(out)


def from_roman(s: str) -> int:
    """Parse a valid standard Roman numeral (case-insensitive) into an int.

    Case policy: **case-insensitive** -- the input is upper-cased before it is
    validated, so ``"xiv"`` and ``"XIV"`` both decode to 14.

    Accepts only the canonical spelling of each value in 1..3999: the symbol
    values are summed leniently, then the candidate is re-encoded with
    ``to_roman`` and required to equal the upper-cased input. This makes
    ``to_roman`` the single source of truth for the grammar.

    Raises:
        ValueError: if ``s`` is not a ``str``; is empty or whitespace-only;
            contains any character outside ``{I,V,X,L,C,D,M}`` (including Unicode
            roman look-alikes); is a non-canonical spelling (e.g. ``IIII``,
            ``VV``, ``XM``, ``VX``, ``IC``, ``VIV``); or sums out of range
            (e.g. ``MMMM``). Never raises ``TypeError``/``IndexError`` and never
            returns a bogus int.
    """
    if not isinstance(s, str):
        raise ValueError(f"expected str, got {type(s).__name__}: {s!r}")  # noqa: TRY004
    up = s.upper()
    if not up.strip():
        raise ValueError(
            f"empty or whitespace-only string is not a valid Roman numeral: {s!r}"
        )
    total = 0
    prev = 0
    for ch in up:
        if ch not in _VALUES:
            raise ValueError(f"invalid character {ch!r} in {s!r}")
        val = _VALUES[ch]
        total += val - 2 * prev if val > prev else val
        prev = val
    if not (1 <= total <= 3999) or to_roman(total) != up:
        raise ValueError(f"non-canonical or out-of-range Roman numeral: {s!r}")
    return total
