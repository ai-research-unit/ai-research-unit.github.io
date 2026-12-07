# __The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components: $0.0570\lambda_1^{2}$ (simplified)__

----> <a href="../articles_physics/the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At $\lambda_2=0$ one loop adds

$$
V_1\supset\frac{9}{16\pi^2}\,\lambda_1^2\,\rho^4\ln\frac{\rho^2}{\mu^2}\qquad\text{against the doublet's}\qquad \frac{3\lambda^2}{16\pi^2}\,\rho^4\ln\frac{\rho^2}{\mu^2},
$$

so the matrix's coefficient is $0.0570\,\lambda_1^2$, three times a doublet's at equal coupling, and it comes from a Hessian computed here and diagonalised exactly, because the identity background has enough symmetry for the blocks to separate.

## The Load-Bearing Ideas

### 1. The coefficient, and not the whole potential

The constant and the $-\tfrac32$ are scheme-dependent; the coefficient of $\rho^4\ln\rho^2$ is not — it is the one number in a one-loop effective potential that survives a change of renormalisation scheme, and it is the number the corpus's other effective-potential articles report.

### 2. The reduction, and the assumptions it names

$$
V_{\mathrm{eff}}(\Xi_0)=V(\Xi_0)+\frac{1}{64\pi^2}\operatorname{STr}\Bigl[M^4\Bigl(\ln\frac{M^2}{\mu^2}-\frac32\Bigr)\Bigr],\qquad M^2_{ij}=\frac{\partial^2V}{\partial\chi_i\partial\chi_j}\bigg|_{\Xi_0},
$$

with $\chi_i$ the sixteen real components, $\mu$ the renormalisation scale and $M^2$ the Hessian; the $\tfrac{1}{64\pi^2}$ is per real scalar degree of freedom, and sixteen components mean sixteen modes and no more.

Three assumptions, each named: the background is constant, so gradient terms are dropped and the result is a potential and not an action; the tree potential is the whole of the tree level, and no other field has a background — the connection and ghost determinants then drop out, because the identity background commutes with every generator and no vector mass depends on $\rho$, while the fermion determinant does not, because the Yukawa turns the same background into a mass $y_i\rho/2$ for each of the eight Weyl fields; and the expansion is one loop, first order in $\frac{1}{2\pi}$.

The direction is chosen for a reason: the identity $\Xi_0=\frac{\rho}{2}\mathbb{1}$ is the phase's most symmetric point, and its little group is all of $\mathrm{SU}(4)$, so the Hessian's blocks are fixed by symmetry and no numerical diagonalisation is needed.

### 3. The Hessian, block by block

Write $\Xi=\frac{\rho}{2}\mathbb{1}+\eta$ with $\eta$ Hermitian and split $\eta=h+\frac{t}{4}\mathbb{1}$ with $h$ traceless and $t=\operatorname{tr}\eta$; then $\operatorname{tr}\Xi^2=\rho^2+\rho t+\operatorname{tr}h^2+\tfrac14t^2$, and expanding $V=\mu^2\operatorname{tr}\Xi^2+\lambda_1\operatorname{tr}\Xi^4+\lambda_2(\operatorname{tr}\Xi^2)^2$ to second order gives

$$
V_2=\Bigl(\mu^2+\tfrac32\lambda_1\rho^2+2\lambda_2\rho^2\Bigr)\operatorname{tr}h^2+\Bigl(\mu^2+\tfrac32\lambda_1\rho^2+6\lambda_2\rho^2\Bigr)\frac{t^2}{4}.
$$

| block | degeneracy | $m^2/\rho^2$ at large $\rho$ | at $\lambda_2=0$ |
|---|---|---|---|
| the traceless Hermitian $h$ | $15$ | $\tfrac32\lambda_1+2\lambda_2$ | $\tfrac32\lambda_1$ |
| the trace direction | $1$ | $\tfrac32\lambda_1+6\lambda_2$ | $\tfrac32\lambda_1$ |
| total | $\mathbf{16}$ | | |

The $15+1=16$ is the check on the decomposition, and it is the same $15+1$ the representation gives: the traceless block is the adjoint and the trace block is the singlet. The calculation is on the two-quartic slice $\mu_s=\lambda_3=\lambda_4=0$, and the restriction is not cosmetic: the trace terms make the identity a non-stationary point, contributing a linear term in $t$, $\bigl(4\mu_s\rho+8\lambda_3\rho^3+32\lambda_4\rho^3\bigr)t$, which vanishes only for a tuned $\rho$ — so the identity is the right background exactly when the trace channel is switched off, and on that slice the $36$ below is exact, while with the trace terms present the coefficient is the same $36$ plus a $t$-dependent piece this article does not quote. The trace block and the traceless block differ by $4\lambda_2\rho^2$ because $\operatorname{tr}\Xi^2$ contains $t$ linearly, so the $\lambda_2$ term contributes to the trace direction twice over and to the traceless part not at all — a block-diagonal Hessian with unequal blocks is what a two-quartic potential looks like.

### 4. The coefficient $36\lambda_1^2/64\pi^2$

$$
\mathcal{C}=\frac{1}{64\pi^2}\Bigl[15(\tfrac32\lambda_1+2\lambda_2)^2+(\tfrac32\lambda_1+6\lambda_2)^2\Bigr],
$$

and at $\lambda_2=0$ the bracket is $15\cdot\tfrac94\lambda_1^2+\tfrac94\lambda_1^2=36\lambda_1^2$, so

$$
\mathcal{C}=\frac{36\lambda_1^2}{64\pi^2}=\frac{9\lambda_1^2}{16\pi^2}=0.0570\,\lambda_1^2 .
$$

Two checks on $36$: it is $15\cdot\tfrac94+1\cdot\tfrac94$, fifteen traceless modes and one trace mode all at the same mass $\tfrac32\lambda_1\rho^2$ when $\lambda_2=0$; and $36=16\cdot\tfrac94$, so the coefficient is $9/(16\pi^2)$ per the canonical $\frac{1}{64\pi^2}\times36$.

The sign is positive for the scalar sector, and the scalar sector is not the whole of one loop: $\mathcal{C}>0$ for $\lambda_1>0$, so the scalar modes raise the potential at large field and cannot destabilise it from above, acting against the tree term only where $\ln(\rho^2/\mu^2)<0$, that is $\rho<\mu$. The fermion loop subtracts, $-\frac{1}{64\pi^2}(y_1^4+y_2^4)\rho^4\ln(\rho^2/\mu^2)$, so at $y_1=y_2=y$ the total coefficient is $\frac{1}{16\pi^2}\bigl(9\lambda_1^2-\tfrac12y^4\bigr)$, positive only for $y^4<36\lambda_1^2$ — the positivity below is the scalar sector's, and the condition that carries it to the potential is the fermion's.

### 5. The doublet, computed the same way

| quantity | the doublet | the matrix, $\lambda_2=0$ |
|---|---|---|
| real components | $4$ | $16$ |
| the background | $\frac{1}{\sqrt2}(0,\rho)$ | $\frac{\rho}{2}\mathbb{1}$ |
| the tree quartic | $\tfrac{\lambda}{4}\rho^4$ | $\tfrac{\lambda_1}{4}\rho^4$ |
| $\sum m^4/\rho^4$ | $12\lambda^2$ | $36\lambda_1^2$ |
| the coefficient | $\frac{3\lambda^2}{16\pi^2}=0.0190\lambda^2$ | $\frac{9\lambda_1^2}{16\pi^2}=0.0570\lambda_1^2$ |
| the ratio | $1$ | $\mathbf{3}$ |

The ratio is three, not four: sixteen components against four would give four if all masses were equal, but the matrix's masses are all $\tfrac32\lambda_1\rho^2$ at $\lambda_2=0$ while the doublet's are $3\lambda\rho^2$ once and $\lambda\rho^2$ three times, so $36/12=3$ — the matrix has four times the components and each is half as heavy in $m^2$, and the two effects do not cancel, since the doublet's heavier radial mode carries most of its $\sum m^4$. The doublet's row is a check and not an import: its Hessian at $\frac{1}{\sqrt2}(0,\rho)$ has one eigenvalue $3\lambda\rho^2$ and three at $\lambda\rho^2$, so $\sum m^4=12\lambda^2\rho^4$ and the coefficient is $\frac{12}{64\pi^2}=\frac{3}{16\pi^2}$ — the method is the same method, which is what makes the comparison a comparison.

### 6. Where the tree term still wins, and what is not computed

$$
V_0\simeq\frac{\lambda_1}{4}\rho^4,\qquad V_1\simeq\frac{9\lambda_1^2}{16\pi^2}\rho^4\ln\frac{\rho^2}{\mu^2},\qquad \frac{V_1}{V_0}=\frac{9\lambda_1}{4\pi^2}\ln\frac{\rho^2}{\mu^2},
$$

and setting the ratio to one at $\lambda_1=1$ gives $\ln(\rho^2/\mu^2)=\frac{4\pi^2}{9}=4.386$, hence $\rho=8.96\,\mu$. So the one-loop term is smaller than the tree term only for $\rho\lesssim9\mu$ and larger beyond it — not a failure of the potential but the statement that a one-loop calculation about a background far from the renormalisation scale is not a calculation, the symmetric phase's neighbourhood $\rho\ll\mu$ being exactly where the expansion is good. The corollary is the article's honesty: the coefficient is a number, and using it to decide the fate of the symmetric minimum at $\rho\sim v_C$ would extrapolate a one-loop result by many orders of magnitude in field — what it legitimately does is establish the sign and the size, not predict $v_C$.

Four omissions: other directions of the background, since at $\Xi_0\propto D$ the little group is $\mathrm{U}(3)$ and the Hessian splits into four blocks, the coefficient there being the article's Correction rather than the body, some four hundred times larger at the working point; the two-loop term, of order $\lambda^3$, omitted and declared rather than estimated; the representative and ghost determinants, field-independent at the identity because $[\mathbb{1},t_a]=0$ for all fifteen, a property of this background and not of the phase; and resummation, which at $\rho\gg\mu$ the large logarithm demands and which the corpus's other effective-potential articles also do not perform.

## Five-Sentence Summary

1. The one-loop coefficient of $\rho^4\ln\rho^2$ is the one scheme-independent number, and it follows from a Hessian exactly diagonalised at the identity background.
2. The Hessian splits into fifteen traceless modes and one trace mode, all at $\tfrac32\lambda_1\rho^2$ when $\lambda_2=0$, with the trace channel switched off because it makes the identity non-stationary.
3. The coefficient is $36\lambda_1^2/64\pi^2=0.0570\lambda_1^2$, positive for $\lambda_1>0$, but the fermion loop subtracts and leaves positivity only for $y^4<36\lambda_1^2$.
4. The doublet's $12\lambda^2/64\pi^2$ makes the ratio three and not four, because the matrix's sixteen modes are half as heavy in $m^2$ as the doublet's radial mode.
5. The one-loop term overtakes the tree term only beyond $\rho=8.96\mu$, so the coefficient fixes the sign and size and does not predict $v_C$.

## One-Sentence Version

A Hessian of fifteen equal-mass traceless modes and one trace mode gives the scheme-independent coefficient $36\lambda_1^2/64\pi^2=0.0570\lambda_1^2$, three times a doublet's, valid below $\rho\approx9\mu$ where the tree term still wins.

## What This Simplification Omits

- The phase-direction remark's full argument, the checks table, the summary, the notation table and further reading.

Kept: both displays of the claim; the scheme-independence argument; the $V_{\mathrm{eff}}$ formula and the $\tfrac{1}{64\pi^2}$; all three assumptions including the fermion determinant; the $15+1$ table with both masses; the slice restriction with the linear term; the $4\lambda_2\rho^2$ explanation; the coefficient formula and the $36$ checks; the sign discussion with the fermion subtraction and $y^4<36\lambda_1^2$; the doublet table with $12\lambda^2$, $0.0190$ and the ratio three; the $\sum m^4$ comparison; the $4.386$ and $8.96\mu$ values; the extrapolation warning; and all four omissions.
