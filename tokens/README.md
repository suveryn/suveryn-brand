# tokens

The design tokens: colours, the type scale, spacing, radii, shadows and badge sizes. The spec is the guidelines, from [*Colours are written in OKLCH*](../guidelines/brand-guidelines.md#colours-are-written-in-oklch) to [*Iconography*](../guidelines/brand-guidelines.md#iconography).

- `tokens.json`: every token value, versioned; written by `palette.py`, never edited by hand.
- `palette.py`: the palette's rules, the type scale, the radii, the three shadows and the badge sizes; writes `tokens.json`, and `--check` verifies it and every contrast pair.
- `to_oklch.py`: writes each colour as OKLCH from its sRGB hex; `--check` verifies every value round-trips.
- `LICENSE`: MIT, for this folder: the tokens and the scripts.
