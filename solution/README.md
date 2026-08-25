# roman — integer ↔ Roman numeral conversion

A dependency-free, pure-Python (stdlib-only, Python ≥ 3.11) library that converts
between integers and standard Roman numerals over the range **1..3999**, using the
canonical subtractive form (`4 → IV`, `9 → IX`, `40 → XL`, `90 → XC`, `400 → CD`,
`900 → CM`). No I/O, no network, no filesystem, no mutable module-level state.

## Public API

- `to_roman(n: int) -> str` — Encode an integer in `[1, 3999]` to its canonical
  Roman numeral. Raises `ValueError` if `n` is a `bool`, is not an `int`, or is
  outside `[1, 3999]`.
- `from_roman(s: str) -> int` — Decode a valid standard Roman numeral back to an
  integer. Raises `ValueError` if `s` is not a `str`, is empty/whitespace-only,
  contains an invalid character, or is a non-canonical / out-of-range spelling
  (e.g. `IIII`, `VV`, `MMMM`).

## Case-sensitivity policy

**Case-insensitive.** `from_roman` upper-cases its input before validating, so
`from_roman("xiv") == 14` and `from_roman("XIV") == 14` both hold. This matches
the `from_roman` docstring in `solution/roman.py`.

## Usage

```python
from solution.roman import to_roman, from_roman

print(to_roman(2024))      # "MMXXIV"
print(from_roman("MMXXIV"))  # 2024
print(from_roman("xiv"))     # 14  (case-insensitive)
```

## Running the tests

From the repository root, run `pytest` (the suite lives in `tests/test_roman.py`).
