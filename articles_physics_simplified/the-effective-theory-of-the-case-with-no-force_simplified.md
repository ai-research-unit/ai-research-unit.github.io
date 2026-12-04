# __The Effective Theory of the Case With No Force: The Legendre Transform and the Yukawa Determinant (simplified)__

----> <a href="../articles_physics/the-effective-theory-of-the-case-with-no-force.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The case's 1PI effective action is the classical scalar action plus a two-term one-loop potential — the scalar's $+0.0570\lambda_{1}^{2}\rho^{4}\ln(\rho^{2}/\mu^{2})$ and the fermion's $-\tfrac14y^{4}\rho^{4}\ln(\rho^{2}/\mu^{2})/16\pi^{2}$ — with the gauge term absent. The sign flip at $y=2.449\sqrt{\lambda_{1}}$ survives untouched.

## The Load-Bearing Ideas

### 1. Three sectors, one deleted

| sector | contribution | at the value |
|---|---|---|
| sixteen scalars | $+9\lambda_{1}^{2}\rho^{4}\ln(\rho^{2}/\mu^{2})/16\pi^{2}$ | present |
| four Dirac fermions | $-\tfrac14y^{4}\rho^{4}\ln(\rho^{2}/\mu^{2})/16\pi^{2}$ | present |
| fifteen connections | order $g_{4}^{4}$ | absent |

The gauge term is absent for the right reason: its coefficient is quartic in the coupling, and there is no gauge loop in $\Gamma$ at all, because the gauge Gaussian was a constant and contributed nothing field-dependent. The two statements agree.

The normalisation uses $\operatorname{tr}\mathbb{1}=4$ and sixteen *real* scalars — the factor a reader loses by counting eight complex components or forgetting the trace's four.

### 2. The surviving combination and its flip

$$
\mathcal C=\frac{1}{16\pi^{2}}\Bigl(9\lambda_{1}^{2}-\tfrac14y^{4}\Bigr),
$$

positive for $y^{4}<36\lambda_{1}^{2}$, i.e. $y<2.449\sqrt{\lambda_{1}}$. Above the threshold the fermion loop lets the potential turn over at large field. That is a statement about the shape of $\Gamma$ at large field, not an instability of a vacuum — the vacuum is below $M_{\mathrm{VR}}$.

Neither surviving term contains $g_{4}$, so the flip's position is the parent's to the digit. What the value changes is that the parent's third, negative gauge contribution is gone, so the case's flip sits at the threshold exactly while the parent's sits slightly below.

### 3. The tower and the cut

The derivative expansion above dimension four is unchanged in the matter sector, with the gauge operators absent. The dimension-four cut is the category's premise, not a corner: it is what makes the display eleven rows, and setting a coupling to zero moves no dimension.

### 4. The boundary

Exact as a case — the gauge sector is done, not approximated — and empty as a truncation: the case says nothing about $\Lambda$, nothing about a cutoff's meaning, and nothing beyond the cut. Every quantity the effective theory is *for* — the decay's loop corrections, the quartic's running, the large-field shape — is a matter-sector statement, which is exactly where the case's content lives.

### 5. The numbers behind the coefficient

$$
\mathcal C=\frac{1}{64\pi^{2}}\Bigl[15\bigl(\tfrac32\lambda_{1}+2\lambda_{2}\bigr)^{2}+\bigl(\tfrac32\lambda_{1}+6\lambda_{2}\bigr)^{2}\Bigr]
\;\xrightarrow[\lambda_{2}=0]{}\;\frac{36\lambda_{1}^{2}}{64\pi^{2}}=\frac{9\lambda_{1}^{2}}{16\pi^{2}} .
$$

Fifteen traceless modes in the first bracket and one trace mode in the second, which is why $36=15\cdot\tfrac94+1\cdot\tfrac94$ and not $16\cdot(\tfrac32\lambda_{1})^{2}$ read as one block. On the two-quartic slice $\mu_{s}=\lambda_{3}=\lambda_{4}=0$, which is what makes the identity background stationary.

| | the doublet | the matrix |
|---|---|---|
| $\sum m^{4}/\rho^{4}$ | $12\lambda^{2}$ | $36\lambda_{1}^{2}$ |
| the coefficient | $3\lambda^{2}/16\pi^{2}$ | $9\lambda_{1}^{2}/16\pi^{2}$ |
| the ratio | $1$ | $3$ |

Three and not four, because the doublet's radial mode is heavier than the matrix's uniform modes. The loop overtakes the tree at $\rho=8.96\mu$ for $\lambda_{1}=1$, and at $\lambda_{1}=0.1$ the crossover moves out to $3\times10^{9}\mu$.

The identity background's coefficient is *not* the vacuum's: at $\lambda_{1}=-0.05$ the vacuum gives $\mathcal C=0.060$ against $1.4\times10^{-4}$, some four hundred times larger. The article leads with the small number because the fermion threshold is expressed against it, and says the large one so nobody carries it to the wrong background.
