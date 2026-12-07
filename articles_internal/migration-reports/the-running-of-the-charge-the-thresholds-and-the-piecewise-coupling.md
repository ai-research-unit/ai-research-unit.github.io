# the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling

Class A, **13 hard rows and 23 unit sites** (article 13 / 13, mirror 10 / 10). Nine thresholds, one pole, one logarithm.

## Values — the nine masses

| species | printed | replaced by |
|---|---|---|
| $e$ | $0.511$ MeV | $1.6698\times10^{-23}$ |
| $\mu$ | $105.66$ MeV | $3.4526\times10^{-21}$ |
| $\tau$ | $1.777$ GeV | $5.8066\times10^{-20}$ |
| $u$ | $\sim2.2$ MeV | $\sim7.1888\times10^{-23}$ |
| $d$ | $\sim4.7$ MeV | $\sim1.5358\times10^{-22}$ |
| $s$ | $\sim93$ MeV | $\sim3.0389\times10^{-21}$ |
| $c$ | $1.27$ GeV | $4.1499\times10^{-20}$ |
| $b$ | $4.18$ GeV | $1.3659\times10^{-19}$ |
| $t$ | $172.7$ GeV | $5.6432\times10^{-18}$ |

Two entries, `MeV` and `GeV`, ten to one; the `\sim` on the three light quarks is kept, because it is the page's
statement about the size of the uncertainty and not a unit.

## The table is a threshold ladder, and its ratios are the physics

Each species contributes only above its mass. The migration has to keep the gaps, not just the numbers, and the gaps
close: $m_\mu/m_e=3.4526\times10^{-21}/1.6698\times10^{-23}=206.8$ and $m_t/m_e=337\,965$, the same two numbers the old
table gave. **A table of masses is a table of ratios between its own rows**, so a single wrong entry breaks the
neighbouring row's threshold and nothing on the page would show it.

## The pole: the exponent is a logarithm, the scale is not

| printed | after |
|---|---|
| $e^{645}$ times the reference scale, "some $10^{280}$ GeV" | "some $3.2676\times10^{260}$" |
| $e^{645.8}=10^{280.5}$ | unchanged — both sides are logarithms of a ratio |
| "at $1$ GeV puts the pole at $10^{280.5}$ GeV" | "at $3.2676\times10^{-20}$ puts the pole at $1.0333\times10^{261}$" |

The exponent survives untouched because it is $\frac{3\pi}{2}\alpha^{-1}$, a pure number. The scale does not: the same
pole moves from 280 decades to 261, and **the page's own arithmetic $280.5-19.5=261$ is the check** that the conversion
used the same entry as the rest of the page ($\log_{10}3.267\,634\times10^{-20}=-19.486$).

## The logarithm's base is wrong on the page, and the migration does not fix it

"$\ln(1\ \mathrm{GeV}/m_e)\approx3.3$ decades" becomes
"$\ln(3.2676\times10^{-20}/1.6698\times10^{-23})\approx3.3$ decades". The argument was a dimensionful ratio and is now a
ratio of two Planck numbers, which is what the migration owes it. But $\ln(1957)=7.58$ and $\log_{10}(1957)=3.29$: the
printed **3.3 is the base-10 value under an `\ln`**. It is preserved as printed and recorded here — the same species as
the `dimensional-transmutation` logarithm, one level up (there the argument had no unit, here the base is not the one
named).

## A gate hit, not a unit hit

`$\theta=2\pi S/h$` fired shape `[6]` (a symbol immediately after `\pi`) once per file. The repair is the thin space,
`2\pi\,S/h`, and it changes no number: the action in these units is already dimensionless and $h=1$, so the display
means the same thing with or without the space. Gate `[6]` 1 → 0, sweep unchanged.

## Left alone

$\alpha^{-1}=137.036$, $\sum_fQ_f^{2}=14/3$, $\frac{2}{3\pi}$, $3+\frac43+\frac13$, $645.8$, $280.5$, $100$,
$3.3$ decades, `\sim`, the charge columns $Q_f$ and $Q_f^2$, and the three light-quark `\sim` marks.

## Sentences

Article: one, above the mass table (the first Planck number on the page). Mirror: one, above the same table. Both
`once`; sweep nine zeros; gate `PASS` on both.
