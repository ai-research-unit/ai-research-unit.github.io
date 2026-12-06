# the-newtonian-limit-closing-the-chain

Class A singleton, one word. Committed on `migrate/ratios`.

## Values

None. The sweep's single hit was the phrase "the time coordinate in metres" (§*Conventions*), a unit named rather than
measured; the file carries no number with a unit.

## The unit named

| before | after | site |
|---|---|---|
| "the time coordinate in metres, $r'_{t}=ct$" | "the time coordinate in Planck lengths, $r'_{t}=t$" | §*Conventions*, first paragraph |

The same edit pattern as `central-forces-and-the-classical-kepler-problem-in-biquaternionic-form` ("in seconds" → "in
Planck times") and `curved-spacetime-and-the-biquaternion-framework` ("all four in metres" → "in Planck lengths"). The
equation follows the sentence: $c=1$ means the time coordinate is a length and $r'_{t}=t$.

## Constants replaced — 27 displays in the article, 19 in the mirror

This page is the corpus's own statement of the chain $\rho\to\bar h_{00}\to g_{00}\to\xi_{\mathrm{grv}}$, so $G$ appears
in every link of it and $c$ in every place the time coordinate or an interval is written. Both are $1$ and are deleted:

| before | after |
|---|---|
| $\Box_{\Phi}\bar h_{\imath\jmath}=-\tfrac{16\pi G}{c^{4}}T_{\imath\jmath}$ | $\Box_{\Phi}\bar h_{\imath\jmath}=-16\pi T_{\imath\jmath}$ |
| $T_{00}=\rho c^{2}$ | $T_{00}=\rho$ |
| $\Delta_{\Phi}\bar h_{00}=-\tfrac{16\pi G}{c^{4}}\rho c^{2}=-\tfrac{16\pi G}{c^{2}}\rho$ | $\Delta_{\Phi}\bar h_{00}=-16\pi\rho$ |
| $\bar h_{00}=\tfrac{16\pi G}{c^{2}}M\cdot\tfrac{1}{4\pi r}=\tfrac{4GM}{c^{2}r}=\tfrac{2r_{s}}{r}$ | $\bar h_{00}=16\pi M\cdot\tfrac{1}{4\pi r}=\tfrac{4M}{r}=\tfrac{2r_{s}}{r}$ |
| $g_{00}=-(1+\tfrac{2\xi_{\mathrm{grv}}}{c^{2}})$ | $g_{00}=-(1+2\xi_{\mathrm{grv}})$ |
| $\tfrac{2\xi_{\mathrm{grv}}}{c^{2}}=-\tfrac{r_{s}}{r}=-\tfrac{2GM}{c^{2}r}$ | $2\xi_{\mathrm{grv}}=-\tfrac{r_{s}}{r}=-\tfrac{2M}{r}$ |
| $\kappa^{2}=\tfrac{16\pi G}{c^{4}}$ (5 sites, incl. the notation table) | $\kappa^{2}=16\pi$ |
| $\bar h_{00}=\kappa^{2}Mc^{2}/(4\pi r)$, $\xi_{\mathrm{grv}}=-\kappa^{2}Mc^{4}/(16\pi r)$ | $\bar h_{00}=\kappa^{2}M/(4\pi r)$, $\xi_{\mathrm{grv}}=-\kappa^{2}M/(16\pi r)$ |
| $g_{00}=-(1-\tfrac{2GM}{c^{2}r})$, $g_{ij}=(1+2\gamma\tfrac{GM}{c^{2}r})\delta_{ij}$ | $g_{00}=-(1-\tfrac{2M}{r})$, $g_{ij}=(1+2\gamma\tfrac{M}{r})\delta_{ij}$ |
| $ds^{2}=-f^{2}c^{2}dt^{2}+\tfrac{dr^{2}}{f^{2}}+r^{2}d\Omega^{2}$ | $ds^{2}=-f^{2}dt^{2}+\tfrac{dr^{2}}{f^{2}}+r^{2}d\Omega^{2}$ |
| $\Gamma_{k,00}=\partial_k\xi_{\mathrm{grv}}/c^{2}$, $x^{0}=ct$ | $\Gamma_{k,00}=\partial_k\xi_{\mathrm{grv}}$, $x^{0}=t$ |
| $r_{s}=2GM/c^{2}$ (3 sites), $\xi_{\mathrm{grv}}=-GM/r$ (2 sites), $r'_t=ct$ (2 sites) | $r_{s}=2M$, $\xi_{\mathrm{grv}}=-M/r$, $r'_t=t$ |
| "and $G$ is Newton's constant" | deleted (the clause named a constant that is now $1$) |
| "whose $G$ is also measured" | "whose coupling is also measured" |

**The arithmetic is unchanged and was checked link by link.** $16\pi\times\tfrac{1}{4\pi}=4$, $4M/r=2r_{s}/r$ with
$r_{s}=2M$, the trace reversal still gives $h_{00}=r_{s}/r$ and $h_{ij}=(r_{s}/r)\delta_{ij}$, and $\gamma=1$ still comes
out of $2M/r=r_{s}/r$. Deleting $G$ and $c$ removes two letters from each display and leaves every ratio.

## The one sentence that had to change with the constant

§*The gravitational constant enters once* said "The constant $16\pi G/c^{4}$ is not chosen: it is what makes the chain
end at the measured $G$." With $G=1$ there is no measured $G$ to end at, so the sentence now reads "The coefficient
$16\pi$ is not chosen: it is what makes the chain end at the measured potential." The claim — the coupling is calibrated
by the matching, not derived from the algebra — is kept, and it is the page's central claim (§*It is not fixed by the
algebra*), so it is the one place where the deletion forced a rewording rather than only a deletion. The same rewording
is applied to §*What the chain does not do* ("the measured $G$ fixes it uniquely" → "the measured strength").

## What was left

- $\gamma=1$, the $10^{-5}$ Cassini bound, "one part in $7.18\times10^{8}$": dimensionless, untouched.
- $\kappa^{2}$ as a letter, and the whole §*It is not fixed by the algebra*: the argument is about a coefficient, and a
  coefficient is what is left after $G$ and $c$ are deleted. Kept entire.
- $4\pi$, $16\pi$, $2r_{s}/r$: pure numbers.

Sweep: `0 0 0 0 0 0 0 0 0` in both files. Gate: 0 hard except check 6, which flags `16\pi M`, `16\pi T` and `\pi M` as
"a symbol immediately after \pi: check the multiplication" — five sites, each read and each an intended product.
KaTeX: 162 spans, 0 failed.
