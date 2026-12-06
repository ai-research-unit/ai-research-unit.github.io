# structure-so-n-over-the-reals-in-physics

Internal file, class D1, two numbers, one value. Committed on `migrate/ratios`.

## Values

| before | after | site |
|---|---|---|
| $E_{n}=-13.6\,\mathrm{eV}/n^{2}$ | $E_{n}=-4.44\times10^{-28}/n^{2}$ | §*The degeneracy is too large for SO(3)* |
| $-13.6\,\mathrm{eV}/n^{2}$ | $-4.44\times10^{-28}/n^{2}$ | notation table, row $E_{n}$ |

The Rydberg in Planck units. Checked twice, because the first attempt was wrong by nine orders of magnitude:

- through joules: $13.6\ \mathrm{eV}=13.6\times1.602\,177\times10^{-19}\ \mathrm{J}=2.179\times10^{-18}\ \mathrm{J}$,
  and $1\ \mathrm{J}=2.039\,497\times10^{-10}$, so $2.179\times10^{-18}\times2.039\,497\times10^{-10}=4.444\times10^{-28}$;
- through the runbook's own row: $1\ \mathrm{eV}=3.267\,634\times10^{-29}$ (it is $\mathrm{GeV}$ that is
  $3.267\,634\times10^{-20}$, three decades up per $10^{3}$), so $13.6\times3.267\,634\times10^{-29}=4.444\times10^{-28}$.

**The trap, recorded.** `MeV` is $10^{-23}$ and `GeV` is $10^{-20}$, but `eV` is $10^{-29}$; reading `eV` as
`MeV`-with-a-different-prefix costs $10^{9}$. The sweep cannot catch a wrong exponent: it sees a unit gone and a
number that looks Planck-sized either way. This is why the cross-check through joules is written into the report.
`the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case` carries $13.6\ \mathrm{eV}
\to4.44\times10^{-28}$, which is the same number and the check that the exponent is right.

## Constants replaced

None.

## Convention sentence

Added once, at §*The degeneracy is too large for SO(3)*, the file's first Planck number.

Sweep: `0 0 0 0 0 0 0 0 0`. KaTeX: checked, 0 failed.
