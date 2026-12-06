# one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase

Migrated 2026-12-06, branch `migrate/ratios`.
## Values replaced

| before | after | where |
|---|---|---|
| $2.33\times10^{5}\ \mathrm{GeV}$ ($M_X$) | $7.61\times10^{-15}$ | article §*The Corpus's Line*; mirror §2; the chain in both |
| $1.22\times10^{19}\ \mathrm{GeV}$ ($M_P$) | $3.99\times10^{-1}$ | article §*The Corpus's Line* |
| $10^{7}\ \mathrm{GeV}$ | $3.27\times10^{-13}$ | article ×4, mirror ×2 |
| $1\ \mathrm{TeV}$ | $3.27\times10^{-17}$ | article ×3, mirror ×2 |
| $17\ \mathrm{GeV}$ | $5.56\times10^{-19}$ | article ×3, mirror ×1 |
| $1\ \mathrm{GeV}$ | $3.27\times10^{-20}$ | article check 7 |
| $\ln(10^{7}/2.33\times10^{5})$ | $\ln(3.27\times10^{-13}/7.61\times10^{-15})$ | article, same log (dimensionless, value $3.759$ unchanged) |
| "at a TeV" | $3.27\times10^{-17}$ | mirror kept-list |

Constants deleted: none. Per-unit symbols: none. Sentence: once in each file, after the section heading
that opens the first paragraph carrying a Planck number.

## Finding: $M_P$ is the reduced Planck mass

The corpus writes $M_P=1.22\times10^{19}\ \mathrm{GeV}$. Under the authority $h=1$ and
$m_P=\sqrt{hc/G}=3.060\,318\times10^{19}\ \mathrm{GeV}$, so $M_P=1/\sqrt{2\pi}=3.99\times10^{-1}$
and **not** $1$. The earlier treatment of $M_P$ as the number $1$ was wrong and is corrected here and in
`the-symbols-in-the-running`; $M_P$ is now carried as a scale name throughout, like $M_X$ and $M_Z$.

## Sweep

```
article   [token 0 bare 0 hybrid 0 word 0 header 0 symbol 0 quotient 0 hbar 0 mixed 0]  PASS
mirror    [token 0 bare 0 hybrid 0 word 0 header 0 symbol 0 quotient 0 hbar 0 mixed 0]  PASS
```

KaTeX: `checked 144 spans, 0 failed`, `checked 74 spans, 0 failed`.

## Collisions

The un-converted $\ln(10^{7}/2.33\times10^{5})$ was a live collision risk: it is a ratio and is scale-free,
so it was rewritten with the converted operands rather than deleted. Read, not dismissed.

## Blocked

None.
