# what-the-coefficient-is-for-in-the-no-scalar-case

Class A, **20 hard rows and 25 unit sites** (article 18 / 21, mirror 4 / 4). **A unit in the page's title**, and the same
QCD scale printed twice in two different units.

## Values

| printed | replaced by | sites |
|---|---|---|
| "the Pole at Twenty-Eight GeV" (title, both files) | "the Pole at $9.2801\times10^{-19}$" | 2 |
| $28.4$ GeV | $9.2801\times10^{-19}$ | 8 article, 1 mirror |
| $2.33\times10^{5}$ GeV ($M_X$) | $7.6136\times10^{-15}$ | 2 article |
| $2.5\times10^{5}$ GeV ($M_{\mathrm{VR}}$) | $8.1691\times10^{-15}$ | 2 article |
| $16.7$ GeV (the parent's pole) | $5.4570\times10^{-19}$ | 5 article, 1 mirror |
| $200$ MeV ($\Lambda_{\mathrm{QCD}}$) | $6.5353\times10^{-21}$ | 1 article, 1 mirror |
| $0.2$ GeV ($\Lambda_{\mathrm{QCD}}$ again) | $6.5353\times10^{-21}$ | 1 article |
| "tens of GeV" | "$\sim10^{-18}$" | 1 article, 1 mirror |

## The title was the first heading the migration had to convert

`__…: The Running, the Pole at Twenty-Eight GeV and No Confinement Above $M_{\mathrm{VR}}$__` — a unit spelled out in
words, in a level-1 heading, in both files. The sweep does not read `#` lines as `header` and the gate's `word` shape
caught it only in the body's item 4. **A title is not filtered by either instrument.** It becomes
`the Pole at $9.2801\times10^{-19}$`, which is the same number the body uses ten times, so the heading and the body agree.

## $\Lambda_{\mathrm{QCD}}$ is printed twice, in two units, and the conversion proves they are one number

The article writes "QCD confines at $200$ MeV" in one paragraph and lists $\Lambda_{\mathrm{QCD}}\approx0.2$ GeV in the
notation table. $200$ MeV and $0.2$ GeV are the same quantity, and after conversion they are the same digits,
$6.5353\times10^{-21}$ — **a page can hide a duplicated scale behind two units, and only the dimensionless form shows
it.**

## A prefactor that is dimensionful inside a purely exponential expression

$M_{\mathrm{pole}}=2.33\times10^{5}\,e^{-9.014}$ mixes the two kinds of number in one display: $2.33\times10^{5}$ GeV is a
scale and $-9.014$ is a pure exponent. The migration converts the first and leaves the second:
$7.6136\times10^{-15}\,e^{-9.014}=9.249\times10^{-19}$, and the page's printed $28.4$ GeV is $9.2801\times10^{-19}$ — the
$0.3\%$ difference is the page's own rounding of $28.4$.

## The logarithm of a ratio of two scales is untouched, and that is a check

"$\ln(2.5/2.33)=0.0704$" stays literally as it is. Written in the new units it is
$\ln(8.1691\times10^{-15}/7.6136\times10^{-15})$, and the ratio is $1.0730$ — the same ratio, because both scales came
from one entry. **A page that takes a logarithm of a ratio of two of its own scales is self-checking**: a single wrong
digit in either would change $0.0704$.

## "tens of GeV" is an order of magnitude, not a number

"the case's strong scale, if any, is at tens of GeV" has no mantissa to convert. It becomes "at $\sim10^{-18}$", which is
the same order (tens of $3.2676\times10^{-20}$), and the qualifier "and below the boundary" still does the work.

## Left alone

$b_0=12$, $34/3$, $0.1520$, $1.9099$, $1.370$, $1.3807$, $0.8511$, $\alpha_4=0.0576$, the $18/17$, $3.9$ and $4.2$
decades, $1.7$ times, $9.014$, $6.959$, $8\pi^2$, and the displayed running equation itself.

## An open item, recorded and not acted on

The page's last line links to `the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen-and-why-the-phase-does-not-confine`, whose **title** is "The Pole
at Seventeen GeV". The link text and that page's title carry a unit in words, and the **file name** carries `gev`. The
migration can change a title; it cannot change a file name without breaking every link. Left as printed here; see the
runbook's open list.

## Sentences

Article: one, at the head of §*Introduction*. Mirror: one, above its `**Claim.**`. Both `once`; sweep nine zeros (two
`mixed` reviews in the article: the boxed display and one table row); gate `PASS` on both.
