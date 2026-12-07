# matching-the-electron-out-the-wilson-coefficients-at-inverse-m

Class A, 15 units: an electron mass, a fourth power of it, and **two coefficients whose dimension is $-4$**.

## Values

| printed | replaced by | arithmetic |
|---|---|---|
| $m_e=0.511$ MeV | $1.66976\times10^{-23}$ | $\times3.267\,634\times10^{-23}$ |
| $m_e^{4}=0.0682$ MeV$^{4}$ (two sites) | $7.7753\times10^{-92}$ | $\times1.140\,076\times10^{-90}$ |
| $c_1=8.7\times10^{-6}$ MeV$^{-4}$ (two sites) | $7.6311\times10^{84}$ | $\times8.771\,349\times10^{89}$ |
| $c_2=1.5\times10^{-5}$ MeV$^{-4}$ (two sites) | $1.3157\times10^{85}$ | same entry |
| "quoted in MeV$^{-4}$" | "carry dimension $-4$" | the unit is deleted, the dimension is the page's own word |

## The two powers are reciprocals, and that is the check

$1\ \mathrm{MeV}^{4}\to1.140\,076\times10^{-90}$ and $1\ \mathrm{MeV}^{-4}\to8.771\,349\times10^{89}$; their product
is $1.000\,000$. The page writes both powers, so a slip in either exponent would break this product — and the same
pair of entries is what carries the coefficients from $10^{-6}$ to $10^{84}$.

## The identity survives, to the page's rounding

$m_e^{4}=(1.66976\times10^{-23})^{4}=7.7734\times10^{-92}$ against the converted $0.0682$ MeV$^{4}$,
$7.7753\times10^{-92}$: a $0.02\%$ gap, which is $0.511^{4}=0.0682$ rounded. Then
$c_1=\alpha^{2}/(90m_e^{4})=5.325\times10^{-5}/(90\times7.7753\times10^{-92})=7.61\times10^{84}$ against the
converted $8.7\times10^{-6}$ MeV$^{-4}$, $7.6311\times10^{84}$ — a $0.28\%$ gap that is the page's rounding of
$8.7$ (the exact quotient is $8.675\times10^{-6}$). The report states both gaps rather than closing them: the page's
arithmetic was already rounded, and the migration preserves the page, not a recomputation.

The ratio is untouched: $1.3157\times10^{85}/7.6311\times10^{84}=1.7241$, and $1.5/8.7=0.1724$ per unit, i.e.
$c_2/c_1=7/4\cdot(1/2)$ exactly as $7\alpha^{2}/360$ against $\alpha^{2}/90$ says.

## What "dimension $-4$" now means

The page's whole point is that the coefficients' dimension fixes the corner's error, $(p/m_e)^{4}$. With no energy
unit left, the dimension is a **number $-4$** and the error is the ratio of momenta to $m_e$ — which the page already
writes. So the sentence "quoted in MeV$^{-4}$" is replaced by "carry dimension $-4$": the same statement, with the
unit that no longer exists named as the exponent it always was.

## Left alone

$\alpha^{2}=5.325\times10^{-5}$, the $90$ and $360$ and $7$, the table's `dimension | 8` (a count of legs and
derivatives), $(p/m_e)^{4}$, $e$, and the four-fermion coefficient $e^{2}/m_e^{2}$ — a *ratio* of two powers, whose
value the page never prints.

## Sentences

Article: one, above §*standing* at $m_e$. Mirror: one, above §*the numbers* at the first Planck number (the mirror
never quotes $m_e$ alone). Both `once`; sweep nine zeros; gate `PASS`.
