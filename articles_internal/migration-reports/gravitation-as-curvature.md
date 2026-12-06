# gravitation-as-curvature

Class A, one unit. Committed on `migrate/ratios`.

## Values

| before | after | site |
|---|---|---|
| $2GM/R^{3}=3.08\times10^{-6}\ \mathrm{s^{-2}}$ | $2GM/R^{3}=1.69\times10^{80}$ | §*Two numbers from one planet* |

Entry used: $\mathrm{s^{-2}}=(7.399\,816\times10^{42})^{2}=5.475\,727\times10^{85}$; $3.08\times10^{-6}\times5.475\,727\times10^{85}=1.686\,5\times10^{80}$, written to the source's three figures.

## Constants replaced

| before | after |
|---|---|
| $8\pi G\left(T_{\mathrm{frm},tt}+\tfrac12T\right)=4\pi G(\rho+3p)$ | $8\pi\left(T_{\mathrm{frm},tt}+\tfrac12T\right)=4\pi(\rho+3p)$ |
| $F=GMm/r^{2}$ | $F=Mm/r^{2}$ |
| $GM/(c^{2}R)=6.96\times10^{-10}$ | $M/R=6.96\times10^{-10}$ |
| $2GM/R^{3}=1.69\times10^{80}$ | $2M/R^{3}=1.69\times10^{80}$ |
| $16\pi G/c^{4}$ (§*Consequence three*, and the link bullet) | $16\pi$ |
| "$f=1-2M/r$ in units $c=1$" (§*Conventions*, and the notation table) | "$f=1-2M/r$" |

The pair was first committed with the units converted and these left standing; the gate's check 6 caught three of them and a read caught the rest. The mirror carried the same $G$ in three places and is fixed in the same commit.

## What was left

- $r_{s}/R=1.3923\times10^{-9}$, $GM/(c^{2}R)=6.96\times10^{-10}$, $1-r_{s}/2R=0.999999999304$: dimensionless, untouched.
- The $M/r^{2}$ table: $r=4M$, $10M$, $100M$ and the ratios are dimensionless. Untouched.

## Sentence

Placed once, as its own paragraph before "Two numbers from one planet", the paragraph whose third sentence carries the only Planck number.

## Sweep

Article: `0 0 0 0 0 0 0 0 1` (mixed, review). Mirror: nine zeros. KaTeX 120 spans, 0 failed.

The review hit is the mixed rule firing on the paragraph: it holds $1.69\times10^{80}$ and a bare-magnitude match inside $1.3923\times10^{-9}$. That number is dimensionless, so the flag is the instrument asking, and the answer is no.

## Mirror

The simplified file carries no dimensional quantity at all (the tidal reading is not repeated), so it takes no sentence and no number.
