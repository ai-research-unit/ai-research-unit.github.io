# ai-physics-review

Class A, 11 units, five conversions — **and every one of them is a scale in a summary table.** This is the corpus's
index page: it does not compute with these numbers, it reports what other articles found, so the migration's job is to
keep the review's claims *checkable against the articles they summarise*.

## Values

| where | printed | replaced by | arithmetic |
|---|---|---|---|
| §*What the identity does not supply* | electron and proton at $1$ GeV | $3.2676\times10^{-20}$ | $\times3.267\,634\times10^{-20}$ |
| §*The models* table, Primordial row | sextet past $250$ TeV (twice) | $8.169\times10^{-15}$ (twice) | $\times3.267\,634\times10^{-17}$ |
| §*The models* table, Left–Right row | $2.23\times10^{-25}$ kg | $1.0246\times10^{-17}$ | $\div2.176\,434\times10^{-8}$ |
| same | $M_{\mathrm{VR}}\gtrsim230$ TeV ($\approx230$, rounded to $250$) | $\gtrsim7.516\times10^{-15}$ ($\approx7.516$, rounded to $8.169$) | |
| mirror §2, §4 | $250$ TeV (three times) | $8.169\times10^{-15}$ | |

## The one conversion that is a mass and not an energy

$2.23\times10^{-25}$ kg is the only kg on the page, and it is the scalar sector's state: $2.23\times10^{-25}\times
5.609\,589\times10^{35}=1.251\times10^{11}$ eV $=125.1$ GeV — the Higgs. Divided by the Planck mass,
$2.176\,434\times10^{-8}$ kg, it is $1.0246\times10^{-17}$. Checked from the other side: $125.1$ GeV $\times
3.267\,634\times10^{-29}=4.088\times10^{-27}$, which is not $1.0246\times10^{-17}$ — the first is in Planck *energies*
and the second in Planck *masses*, and the two differ by the Planck energy $1.956\times10^{9}$ J. The page's kg is a
mass, so it takes the mass route; a reader who converts it as an energy is off by $1.9\times10^{9}$.

## The figures the review repeats are consistent

$230$ TeV $\to7.516\times10^{-15}$ and $250$ TeV $\to8.169\times10^{-15}$: the ratio $250/230=1.087$ survives, which is
the sentence "$\approx230$ TeV, rounded to $250$ TeV in the sextet article". Both appear twice in the article (the model
table states $250$ twice for emphasis) and three times in the mirror.

## Two typesetting corrections the gate required

`2\pi i\nu`, `2\pi\nu` and `2\pi n/\beta` became `2\pi\,i\nu`, `2\pi\,\nu`, `2\pi\,n/\beta` — six occurrences on two
table rows. They are not part of the units but they are hard hits, and they are the multiplication the §*Corrections*
row on `\pi` adjacency already names: the gate cannot tell `\pi n` (a product) from `\pin` (a control word), so the
corpus writes the thin space.

## Left alone

$\alpha=0.007297$ is not on this page; the $19$ parameters, $15=9+6$, $4\times4=16$, the spectrum
$0^{9}\oplus(-4i)^{3}\oplus(+4i)^{3}$, $\mathcal B(K_L\to\mu e)<4.7\times10^{-12}$, the rank five and dimension
fifteen. Every one is a count or a ratio.

## Sentences

Article: once, above §*What the identity does not supply*, whose first line carries the converted \(1\) GeV. Mirror:
once, above §2's bullet, the first converted value.

Sweep and gate: nine zeros and 0 hard in both, sentence `once` in both.
