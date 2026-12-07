# the-curved-dirac-operator-and-its-square

Class B, **three hits, of which one was the instrument's fault**. The page is a symbol table plus conventions, so the
migration is two symbols and one adjective.

## The sites

| printed | replaced by |
|---|---|
| $\frac{h}{2\pi mc}$ in the mass-length row | $\frac{1}{2\pi mc}$ |
| "the coordinates … all four in metres" | "all four in the frame's length" |

The row is the reduced Compton length: $1/(2\pi\nu_m)=\hbar/(mc)$, and $\hbar=1/(2\pi)$ with $h=1$ gives
$1/(2\pi mc)$ — **the $2\pi$ that was in the denominator of $h/2\pi$ stays**, because it is the reduced constant's own
$2\pi$ and not a conversion. A migrator who writes $1/(mc)$ has divided by $h$ twice.

## The false positive, and the instrument change

`in seconds` fired on *"the commonest error in second-hand accounts"*. That is the ordinal inside a compound adjective,
not the unit. The four `WORD_CTX` patterns now require the unit word to be closed by a hyphen as well as by a letter, so
`(?![A-Za-z])` became `(?!-?[A-Za-z])`; `in metres`, `in seconds`, `per kilogram` and `10 kelvin` all still fire, and
`second-hand`, `metre-stick`, `three-second` no longer do. **One regex change, four patterns, and no migrated wording
depends on the old behaviour** — the corpus prints no compound unit adjectives, so nothing legitimate is lost.

## The mirror

Clean on the sweep both before and after; it prints no Compton row and no coordinates remark. No sentence needed.

## Sentences

Article: once, before the first `##` section. Mirror: none.
Sweep eleven zeros on both; gate `PASS` on both.
