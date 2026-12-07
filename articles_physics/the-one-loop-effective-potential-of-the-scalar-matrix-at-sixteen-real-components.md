# __The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components: $0.0570\lambda_1^{2}$__

----> <a href="../articles_physics_simplified/the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What does one loop add to the potential of [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html), and does the correction leave the symmetric minimum standing?

The answer, in one line at $\lambda_{2}=0$.

$$
V_{1}\supset\frac{9}{16\pi^{2}}\,\lambda_{1}^{2}\,\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}}
\qquad\text{against the doublet's}\qquad
\frac{3\lambda^{2}}{16\pi^{2}}\,\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}},
$$

so the matrix's coefficient is $0.0570\,\lambda_{1}^{2}$ and is **three** times a doublet's at equal coupling. The number comes from a Hessian that is computed here and diagonalised exactly, because the identity background has enough symmetry for the blocks to separate.

Why the coefficient and not the whole potential. The constant and the $-\tfrac32$ are scheme-dependent; the coefficient of $\rho^{4}\ln\rho^{2}$ is not. It is the one number in a one-loop effective potential that survives a change of renormalisation scheme, and it is the number the corpus's other effective-potential articles report.

**What this article does.** It reduces the functional determinant to a Hessian, diagonalises it at the identity background, computes the coefficient for general $\lambda_{1}$, $\lambda_{2}$, evaluates it, compares with the doublet, and derives the field range in which the tree term still dominates.

What it does not do. No two-loop, no resummation, no running of the quartics, and no statement about the restructuring itself.

## The Reduction

A constant background turns the determinant into a mass matrix.

$$
V_{\mathrm{eff}}(Ξ_{0})=V(Ξ_{0})+\frac{1}{64\pi^{2}}\operatorname{STr}\Bigl[M^{4}\Bigl(\ln\frac{M^{2}}{\mu^{2}}-\frac{3}{2}\Bigr)\Bigr],
\qquad
M^{2}_{ij}=\frac{\partial^{2}V}{\partial\chi_{i}\partial\chi_{j}}\bigg\rvert_{Ξ_{0}},
$$

with $\chi_{i}$ the sixteen real components of the Hermitian matrix, $\mu$ the renormalisation scale, and $M^{2}$ the Hessian. The $\tfrac{1}{64\pi^{2}}$ is per real scalar degree of freedom, and sixteen components mean sixteen modes and no more.

Three things are being assumed and each is named.

- *The background is constant.* Gradient terms are dropped, so the result is a potential and not an action.
- *The tree potential is the whole of the tree level.* No other field has a background. The connection and ghost determinants then drop out, because the identity background commutes with every generator and no vector mass depends on $\rho$; the fermion determinant does not, because the Yukawa turns the same background into a mass $y_{i}\rho/2$ for each of the eight Weyl fields. That term is computed in [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html).
- *The expansion is one loop.* Every statement below is first order in $\frac{1}{2\pi}$.

The Hessian is evaluated along one direction only, and the direction is chosen for a reason. The identity, $Ξ_{0}=\frac{\rho}{2}\mathbb{1}$, is the phase's most symmetric point; its little group is all of $\mathrm{SU}(4)$, so the Hessian's blocks are fixed by symmetry and no numerical diagonalisation is needed.

## The Hessian, Block by Block

Write $Ξ=\frac{\rho}{2}\mathbb{1}+\eta$ with $\eta$ Hermitian, and split $\eta=h+\frac{t}{4}\mathbb{1}$ where $h$ is traceless and $t=\operatorname{tr}\eta$. Then

$$
\operatorname{tr}Ξ^{2}=\rho^{2}+\rho t+\operatorname{tr}h^{2}+\tfrac14t^{2},
$$

and expanding $V=\mu^{2}\operatorname{tr}Ξ^{2}+\lambda_{1}\operatorname{tr}Ξ^{4}+\lambda_{2}\bigl(\operatorname{tr}Ξ^{2}\bigr)^{2}$ to second order gives

$$
V_{2}=\Bigl(\mu^{2}+\tfrac32\lambda_{1}\rho^{2}+2\lambda_{2}\rho^{2}\Bigr)\operatorname{tr}h^{2}
+\Bigl(\mu^{2}+\tfrac32\lambda_{1}\rho^{2}+6\lambda_{2}\rho^{2}\Bigr)\frac{t^{2}}{4}.
$$

Two blocks, and the counts add to sixteen.

| block | degeneracy | $m^{2}/\rho^{2}$ at large $\rho$ | at $\lambda_{2}=0$ |
| --- | --- | --- | --- |
| the traceless Hermitian $h$ | $15$ | $\tfrac32\lambda_{1}+2\lambda_{2}$ | $\tfrac32\lambda_{1}$ |
| the trace direction | $1$ | $\tfrac32\lambda_{1}+6\lambda_{2}$ | $\tfrac32\lambda_{1}$ |
| total | $\mathbf{16}$ | | |

The $15+1=16$ is the check on the decomposition, and it is the same $15+1$ the representation gives: the traceless block is the adjoint and the trace block is the singlet. The whole calculation below is on the two-quartic slice, $\mu_{s}=\lambda_{3}=\lambda_{4}=0$, and the restriction is not cosmetic. The trace terms make the identity a non-stationary point. With $Ξ_{0}=\frac{\rho}{2}\mathbb 1$ and $Ξ=\Xi_{0}+\eta$, the trace-channel pieces contribute a linear term in $t=\operatorname{tr}\eta$, $\bigl(4\mu_{s}\rho+8\lambda_{3}\rho^{3}+32\lambda_{4}\rho^{3}\bigr)t$, which vanishes only for a tuned $\rho$. So the identity background is the right one exactly when the trace channel is switched off, which is the slice the table computes; on that slice the $36$ below is exact, and with the trace terms present the coefficient is the same $36$ plus a $t$-dependent piece that this article does not quote. That gap is named and not hidden: the trace mode's own contribution to the effective potential is a separate computation, and $\mu_{s}>0$ makes the true background traceless rather than proportional to $\mathbb 1$.

Why the trace block and the traceless block differ by $4\lambda_{2}\rho^{2}$. $\operatorname{tr}Ξ^{2}$ contains $t$ linearly, so the $\lambda_{2}$ term contributes to the trace direction twice over — once through $t^{2}$ and once through the cross term — while the traceless part contributes to it not at all. A block-diagonal Hessian with unequal blocks is what a two-quartic potential looks like.

The phase direction is not among these eigenvalues, and that is correct. $V$ depends on $Ξ$ only through $\operatorname{tr}Ξ^{2}$, so the curve $\rho\mapsto\frac{\rho}{2}e^{i\theta}\mathbb{1}$ is not a direction in the Hermitian space at all — a Hermitian matrix has no such phase. The sixteen is closed under the Hessian, which is the statement that the potential's fluctuations are sixteen and not more.

## The Coefficient

The coefficient of $\rho^{4}\ln(\rho^{2}/\mu^{2})$ is the trace of the squared Hessian over $64\pi^{2}$.

$$
\mathcal{C}=\frac{1}{64\pi^{2}}\Bigl[15(\tfrac32\lambda_{1}+2\lambda_{2})^{2}+(\tfrac32\lambda_{1}+6\lambda_{2})^{2}\Bigr].
$$

**Evaluate it.** At $\lambda_{2}=0$ the bracket is

$$
15\cdot\tfrac94\lambda_{1}^{2}+\tfrac94\lambda_{1}^{2}=36\,\lambda_{1}^{2},
\qquad
\mathcal{C}=\frac{36\lambda_{1}^{2}}{64\pi^{2}}=\frac{9\lambda_{1}^{2}}{16\pi^{2}}=0.0570\,\lambda_{1}^{2} .
$$

**Two checks on $36$.** It is $15\cdot\tfrac94+1\cdot\tfrac94$, that is fifteen traceless modes and one trace mode, **all at the same mass** $\tfrac32\lambda_{1}\rho^{2}$ when $\lambda_{2}=0$. And $36=16\cdot\tfrac94$, so the coefficient is $9/(16\pi^{2})$ per the canonical $\frac{1}{64\pi^{2}}\times 36$.

The sign is positive for the scalar sector, and the scalar sector is not the whole of one loop. $\mathcal{C}>0$ for $\lambda_{1}>0$, so the scalar modes raise the potential at large field and cannot destabilise it from above; the only place they act against the tree term is where $\ln(\rho^{2}/\mu^{2})<0$, that is $\rho<\mu$. **The fermion loop subtracts**, $-\frac{y^{4}}{64\pi^{2}}\rho^{4}\ln(\rho^{2}/\mu^{2})$ for the four Dirac fields at the one Yukawa $y$, so the total coefficient is $\frac{1}{16\pi^{2}}\bigl(9\lambda_{1}^{2}-\tfrac14y^{4}\bigr)$ and it is positive only for $y^{4}<36\lambda_{1}^{2}$. The positivity below is the scalar sector's, and the condition that carries it to the potential is the fermion's.

## Correction: The Vacuum's Own Background Is Not the Identity

Everything above is computed at $\Xi_{0}=\tfrac{\rho}{2}\mathbb 1$, and that background is not the model's vacuum. The vacuum is $\Xi_{0}=vD$ with $\operatorname{tr}D=0$, and it needs $\lambda_{1}<0$; the identity background gives positive masses only for $\lambda_{1}>0$. The two backgrounds are in **different branches of $\lambda_{1}$**, so the coefficient above is not the one the vacuum sees. Recomputing at $vD$ with $\lambda_{5}=-\lambda_{1}$ so that $t=0$ is stationary ([the trace direction](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html)) and with $\mu_{\Xi}=(14\lambda_{1}+24\lambda_{2})v^{2}$ fixed by the $v$ equation, the Hessian has the spectrum

$$
m^{2}\in v^{2}\Bigl\{\ 0\ (\times6),\quad -8\lambda_{1}\ (\times8),\quad
-32\lambda_{1}+\frac{4\mu_{s}}{v^{2}}\ (\times1),\quad 28\lambda_{1}+48\lambda_{2}\ (\times1)\ \Bigr\},
$$

$$
\sum\frac{m^{4}}{v^{4}}=16\Bigl(145\lambda_{1}^{2}+168\lambda_{1}\lambda_{2}+144\lambda_{2}^{2}
-\frac{16\lambda_{1}\mu_{s}}{v^{2}}+\frac{\mu_{s}^{2}}{v^{4}}\Bigr),
$$

so

$$
\mathcal{C}=\frac{1}{4\pi^{2}}\Bigl(145\lambda_{1}^{2}+168\lambda_{1}\lambda_{2}+144\lambda_{2}^{2}
-\frac{16\lambda_{1}\mu_{s}}{v^{2}}+\frac{\mu_{s}^{2}}{v^{4}}\Bigr).
$$

**The blocks, read by the little group.** At $vD$ the unbroken group is $\mathrm{U}(3)$, and the sixteen components split into four blocks, one per eigenvalue. Six directions are flat: they are the coset, the six would-be Goldstones, and the potential is constant on the orbit because it is a function of traces. Eight sit at $-8\lambda_{1}v^{2}$, the octet, independent of $\lambda_{2}$ and of $\mu_{s}$. The last two are $\mathrm{U}(3)$ singlets: the trace direction, at $-32\lambda_{1}v^{2}+4\mu_{s}$, and the traceless singlet $\propto\operatorname{diag}(1,1,1,-3)$, at $(28\lambda_{1}+48\lambda_{2})v^{2}$. They do not mix, because the only mixing term is $\mu_{s}(\operatorname{tr}\delta\Xi)^{2}$ and the second direction is traceless — which is why no square root appears. The identity background has none of this structure: all sixteen masses are equal there, and the difference between the two coefficients is the difference between one block and four.

**The numbers.** At $\lambda_{1}=-0.05$, $\lambda_{2}=0.1$, $\mu_{s}=0.5$ with $\mu_{\Xi}=1$, so that $v^{2}=1/(14\lambda_{1}+24\lambda_{2})=0.588$, the spectrum is $0^{6}\oplus(0.4)^{8}\oplus(3.4,5.0)$ in units of $v^{2}$, $\sum m^{4}/v^{4}=37.8$ and $\mathcal{C}=0.060$ — against $0.0570\lambda_{1}^{2}=1.4\times10^{-4}$ from the identity background at the same $\lambda_{1}$, a factor of some four hundred. The coefficient is **two and a half orders of magnitude larger**, and it mixes $\lambda_{2}$ and $\mu_{s}$ in a way the $\lambda_{2}=0$ slice hides.

**Why the $\lambda_{2}=0$ slice is the wrong slice.** At the $D$ vacuum, $\lambda_{2}=0$ with $\lambda_{1}<0$ is outside the boundedness cone $\lambda_{1}+\lambda_{2}\ge0$, so the potential is unbounded and the "coefficient at $\lambda_{2}=0$" is a number for a potential that has no vacuum. The doublet comparison of the next section inherits the same restriction.

**The stability condition.** On this slice one eigenvalue carries the condition. With $\lambda_{1}<0$ the octet $-8\lambda_{1}$ and the trace entry $-32\lambda_{1}+4\mu_{s}/v^{2}$ are positive for every $\mu_{s}\ge0$, so the only entry that can turn is the singlet, and the condition is $\lambda_{2}\ge-\tfrac{7}{12}\lambda_{1}$ — which the boundedness cone $\lambda_{1}+\lambda_{2}\ge0$ already implies, since $-\tfrac{7}{12}\lambda_{1}<\lvert\lambda_{1}\rvert$. At $\lambda_{1}=-0.05$, $\lambda_{2}=0.05$, $\mu_{s}=0.5$ with $\mu_{\Xi}=1$ the spectrum is $0^{6}\oplus(0.4)^{8}\oplus(1.0,2.6)$, positive throughout, so $vD$ is a minimum there. $\mu_{s}$ enters only with a positive coefficient and cannot destabilise the point; the $\mu_{s}$ condition of [the trace direction](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html) belongs to the $\lambda_{5}=0$ potential, where $t=0$ is not stationary in the first place, and not to the tuned slice used here. What this article establishes is the sign and the size: at the real vacuum the scalar one-loop coefficient is two and a half orders above the value quoted above, and the quoted value is evaluated off-vacuum.

## Comparison With the Doublet

The same computation for a doublet, done the same way.

| quantity | the doublet | the matrix, $\lambda_{2}=0$ |
| --- | --- | --- |
| real components | $4$ | $16$ |
| the background | $\frac{1}{\sqrt2}(0,\rho)$ | $\frac{\rho}{2}\mathbb{1}$ |
| the tree quartic | $\tfrac{\lambda}{4}\rho^{4}$ | $\tfrac{\lambda_{1}}{4}\rho^{4}$ |
| $\sum m^{4}/\rho^{4}$ | $12\lambda^{2}$ | $36\lambda_{1}^{2}$ |
| the coefficient | $\dfrac{3\lambda^{2}}{16\pi^{2}}=0.0190\lambda^{2}$ | $\dfrac{9\lambda_{1}^{2}}{16\pi^{2}}=0.0570\lambda_{1}^{2}$ |
| the ratio | $1$ | $\mathbf{3}$ |

The ratio is three, not four, and the difference is worth one sentence. Sixteen components against four would give a factor of four if all masses were equal; the matrix's masses are all equal to $\tfrac32\lambda_{1}\rho^{2}$ at $\lambda_{2}=0$ while the doublet's are $3\lambda\rho^{2}$ once and $\lambda\rho^{2}$ three times, so the ratio is $36/12=3$. The matrix has four times the components and each is half as heavy in $m^{2}$, and the two effects do not cancel: the doublet's heavier radial mode carries most of its $\sum m^{4}$.

The doublet's row is a check and not an import. Its Hessian at $\frac{1}{\sqrt2}(0,\rho)$ has one eigenvalue $3\lambda\rho^{2}$ and three at $\lambda\rho^{2}$, so $\sum m^{4}=12\lambda^{2}\rho^{4}$ and the coefficient is $\frac{12}{64\pi^{2}}=\frac{3}{16\pi^{2}}$. **The method is the same method**, which is what makes the comparison a comparison.

## Where the Tree Term Still Wins

The one-loop term overtakes the tree term at a computable field value, and that value is the expansion's domain.

$$
V_{0}\simeq\frac{\lambda_{1}}{4}\rho^{4},
\qquad
V_{1}\simeq\frac{9\lambda_{1}^{2}}{16\pi^{2}}\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}},
\qquad
\frac{V_{1}}{V_{0}}=\frac{9\lambda_{1}}{4\pi^{2}}\ln\frac{\rho^{2}}{\mu^{2}} .
$$

Setting the ratio to one at $\lambda_{1}=1$,

$$
\ln\frac{\rho^{2}}{\mu^{2}}=\frac{4\pi^{2}}{9}=4.386 ,
\qquad
\rho=8.96\,\mu .
$$

So the one-loop term is smaller than the tree term only for $\rho\lesssim9\mu$, and larger beyond it. That is not a failure of the potential; it is the statement that a one-loop calculation about a background far from the renormalisation scale is not a calculation. The symmetric phase's neighbourhood, $\rho\ll\mu$, is exactly where the expansion is good.

The corollary is the article's honesty. The coefficient is a number; using it to decide the fate of the symmetric minimum at $\rho\sim v_C$ would be an extrapolation of a one-loop result by many orders of magnitude in field. What the coefficient legitimately does is establish the sign and the size, and what it does not do is predict $v_C$.

## What Is Not Computed

Four omissions, each with its consequence.

- *Other directions of the background.* At a background $Ξ_{0}\propto D$ the little group is $\mathrm{U}(3)$ and the Hessian splits into four blocks; that coefficient is the Correction's and not the identity's, and the two differ by a factor of some four hundred. The identity is the body of the article because its blocks separate in one line; the $D$ vacuum is the Correction because it is the vacuum.
- *The two-loop term.* It is of order $\lambda^{3}$ and would shift the coefficient's logarithm; it is omitted and the omission is declared rather than estimated.
- *The representative and ghost determinants.* They are field-independent at the identity background, because $[\mathbb{1},t_{a}]=0$ for all fifteen, so no vector mass depends on $\Xi$ — and that is a property of this background and not of the phase. The fermion determinant is not dropped; it is the term added in §*The Coefficient*.
- *Resummation.* At $\rho\gg\mu$ the logarithm is large and the one-loop term must be resummed; the corpus's other effective-potential articles say the same thing, and none of them resums.

## The Checks

| claim | check | result |
| --- | --- | --- |
| the block dimensions | $15+1$ | $16$ |
| the total modes | the components of a Hermitian $4\times4$ | $16$ |
| the trace block's mass | differentiating $\bigl(\operatorname{tr}Ξ^{2}\bigr)^{2}$ twice | $\tfrac32\lambda_{1}+6\lambda_{2}$ |
| the traceless block's mass | the same, with $t=0$ | $\tfrac32\lambda_{1}+2\lambda_{2}$ |
| $\sum m^{4}/\rho^{4}$ at $\lambda_{2}=0$ | $15\cdot\tfrac94+1\cdot\tfrac94$ | $36$ |
| the coefficient at $\lambda_{2}=0$ | $\frac{36}{64\pi^{2}}$ | $\frac{9}{16\pi^{2}}=0.0570$ |
| the doublet's coefficient | $\frac{12}{64\pi^{2}}$ | $\frac{3}{16\pi^{2}}=0.0190$ |
| the ratio | $36\div12$ | $3$ |
| the crossover field | $\frac{4\pi^{2}}{9}=4.386$ in $\ln(\rho^{2}/\mu^{2})$ | $\rho=8.96\mu$ |

## Summary

The coefficient of $\rho^{4}\ln(\rho^{2}/\mu^{2})$ for the Hermitian scalar matrix at $\lambda_{2}=0$ on the **identity** background is $\frac{9\lambda_{1}^{2}}{16\pi^{2}}=0.0570\lambda_{1}^{2}$, which is three times a doublet's at equal coupling. It is not the vacuum's coefficient: the vacuum is $vD$ and needs $\lambda_{1}<0$, where $\lambda_{2}=0$ is outside the boundedness cone and the coefficient is $\mathcal{C}=\frac{1}{4\pi^{2}}[145\lambda_{1}^{2}+168\lambda_{1}\lambda_{2}+144\lambda_{2}^{2}-16\lambda_{1}\mu_{s}/v^{2}+\mu_{s}^{2}/v^{4}]$ — $0.060$ at $\lambda_{1}=-0.05$, $\lambda_{2}=0.1$, $\mu_{s}=0.5$ with $\mu_{\Xi}=1$. It comes from an exactly diagonalised Hessian: fifteen traceless Hermitian modes and one trace mode, all at $\tfrac32\lambda_{1}\rho^{2}$ when the second quartic vanishes.

The scalar sign is positive, so the scalar modes cannot destabilise the symmetric minimum from above, and the region where they compete with the tree term is $\rho\lesssim9\mu$ at $\lambda_{1}=1$ — which is the region where a one-loop calculation is legitimate anyway. The fermion loop is what can flip that sign, and it does so for $y^{4}>36\lambda_{1}^{2}$.

The comparison with the doublet is the article's useful output. A claim that the matrix sector is "bigger" becomes a number: three, from sixteen components instead of four and mass ratios of three halves against three and one.

And the boundary is stated rather than crossed. The coefficient is computed at one background direction, at one loop, without resummation, and the phase's actual restructuring is many orders of magnitude away in field. The number is a coefficient and not a prediction of $M_{\mathrm{VR}}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Ξ_{0}$ | $\frac{\rho}{2}\mathbb{1}$, the identity background |
| $\eta$ | the Hermitian fluctuation, split as $h+\frac{t}{4}\mathbb{1}$ |
| $h$, $t$ | the traceless part and the trace of $\eta$ |
| $M^{2}$ | the Hessian $\partial^{2}V/\partial\chi_{i}\partial\chi_{j}$ in the sixteen real components |
| $\mathcal{C}$ | the coefficient of $\rho^{4}\ln(\rho^{2}/\mu^{2})$ |
| $\mu$ | the renormalisation scale, not to be confused with $\mu^{2}$ of the potential |

## Further Reading

- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The tree potential this article corrects, and the boundedness cone.
- [The Lagrangian and the Scalar Matrix](the-lagrangian-and-the-scalar-matrix-one-field-one-commutator-four-quartics.html). The kinetic term whose normalisation makes the sixteen components canonical.
- [The Effective Potential and the Coleman–Weinberg Mechanism](the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html). The doublet's coefficient, computed by the same method.
- [The Scalar Content](the-scalar-content-one-matrix-and-ten-survivors.html). Where the count of sixteen comes from.
