# roman — integer ↔ Roman numeral conversion

A dependency-free Python library that converts between integers and standard Roman numerals over the range 1..3999.

## What this is

`solution/roman.py` is a small, pure-Python (standard library only, Python ≥ 3.11) module exposing two functions: `to_roman(n)` encodes an integer in `[1, 3999]` to its canonical Roman numeral using subtractive notation (`4→IV`, `9→IX`, `40→XL`, `90→XC`, `400→CD`, `900→CM`), and `from_roman(s)` decodes a valid standard Roman numeral back to an integer. `from_roman` is **case-insensitive** (it upper-cases its input before validating), and `to_roman` is the single source of truth for the grammar, so the round-trip identity `from_roman(to_roman(n)) == n` holds for every `n` in `[1, 3999]`. Both functions are pure and raise `ValueError` on invalid input.

## Install

No installation needed to use the library — it is standard-library only. Import it directly from the workspace root:

```python
from solution.roman import to_roman, from_roman
```

To run the test suite, create a virtualenv and install the dev-only test dependencies:

```
uv venv
uv pip install pytest hypothesis
```

## Usage

Run these from the workspace root.

Encode and decode:

```python
from solution.roman import to_roman, from_roman

print(to_roman(2024))       # MMXXIV
print(from_roman("MMXXIV")) # 2024
print(from_roman("xiv"))    # 14  (case-insensitive)
```

Expected output:

```
MMXXIV
2024
14
```

Run the tests:

```
.venv/bin/python -m pytest -q
```

Expected output: all tests pass (4062 passed).
