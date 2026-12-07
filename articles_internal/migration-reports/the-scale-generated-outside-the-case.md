# the-scale-generated-outside-the-case

Class A, 22 units: **four scales**, and the page is about the *interval between two of them*, so the conversion has to
preserve a logarithm.

## Values

| printed | replaced by | arithmetic |
|---|---|---|
| $M_{\mathrm{VR}}=2.5\times10^{5}$ GeV (four sites) | $8.1691\times10^{-15}$ | $\times3.267\,634\times10^{-20}$ |
| $M_{X}=2.33\times10^{5}$ GeV (two sites) | $7.6136\times10^{-15}$ | |
| $M_{\mathrm{pole}}\approx28.4$ GeV (nine sites) | $9.2801\times10^{-19}$ | |
| the parent's $16.7$ GeV (two sites) | $5.4569\times10^{-19}$ | |
| "higher in GeV" (mirror) | "higher" | a comparison of two Planck numbers needs no unit |

## The logarithm is the check, and it survives

$\ln(2.5/2.33)=0.0704$, the page's interval. Converted: $\ln(8.1691/7.6136)=0.07042$. A wrong exponent on either
scale would move this number, and nothing else on the page would notice — the two scales differ by only $7\%$, so
their ratio is a $7\%$ measurement of the entry's consistency.

The pole ratio is the second: $28.4/16.7=1.7006$ and $9.2801/5.4569=1.7005$. Both the case's and the parent's pole
move by the same entry, so the page's claim that the case's pole is the higher of the two still holds.

## One line had to be rewritten, not converted

"Their ratio is $2.5\times10^{5}/28.4\approx8.8\times10^{3}$" is a **quotient of two printed scales**, and after the
scales are Planck numbers that line would have printed the old ones again — the exact half-migrated shape the sweep
calls `mixed`. It is now $8.1691\times10^{-15}/9.2801\times10^{-19}\approx8.8\times10^{3}$: the same $8.8\times10^{3}$,
from the converted pair. This is a new standing rule: **a ratio must be rewritten in the converted numbers and not
merely checked against them**, or the page ends up stating a relation between numbers it no longer prints.

## A wrap trap

`$M_{\mathrm{pole}}\approx28.4$` ends a line and `GeV is where` begins the next, so the string `28.4$ GeV` does not
exist in the file and a replace of it silently does nothing — the sweep catches it as a leftover `bare`, but only
because it reads line by line. Three sites in this pair were of that shape. **A number and its unit can be split by a
newline**, and the fix is to replace the number and the unit separately.

## Review hits, both legitimate

`$8.8\times10^{3}$` beside a Planck number (a ratio of two Planck numbers), and `$b_0=12$` / `$4.2$ decades` beside
one (a coefficient and a count of decades). No SI magnitude remains.

## Sentences

Article: one, above §*the scope* at $M_{\mathrm{VR}}$. Mirror: one at its §*claim*. Both `once`; sweep nine zeros
(two and one `mixed` review, above); gate `PASS`.
