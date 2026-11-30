# __The Lagrangian and the Goldstone Effective Action (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-goldstone-effective-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Goldstone field's effective action is derivative-only — $\mathcal L_{\mathrm{eff}}=\frac12\sum_\imath\partial_\imath\vartheta_{\mathrm{fld}}\partial_\imath\vartheta_{\mathrm{fld}}+\frac{c_4}{f^{4}}(\sum_\imath\partial_\imath\vartheta_{\mathrm{fld}}\partial_\imath\vartheta_{\mathrm{fld}})^{2}+\ldots$, a series in the single invariant $X=\sum_\imath\partial_\imath\vartheta_{\mathrm{fld}}\partial_\imath\vartheta_{\mathrm{fld}}$ and invariant under a constant shift — so its leading variation is the massless wave equation $\Box_\Phi\vartheta_{\mathrm{fld}}=0$, the absence of a non-derivative term is the theorem, and every Goldstone leg carries a derivative, which is the Adler zero.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with $e_t=1$, $\vec e_\imath^{2}=-e_t$; $\vartheta_{\mathrm{fld}}$ the canonically normalized phase, $\vartheta_{\mathrm{fld}}=\sqrt2\operatorname{Im}\ln\tilde\Xi$ in the abelian case, so its kinetic term carries no factor of $f$; $\tilde\Xi$ the field; $X=\sum_\imath\partial_\imath\vartheta_{\mathrm{fld}}\partial_\imath\vartheta_{\mathrm{fld}}$ the invariant; $f=\sqrt2v$ the decay constant, the order parameter of the breaking with $v$ the vacuum value; $\Lambda=\sqrt{2\digamma_{\mathrm{qtc}}}v$ the radial mass, the expansion running in $p/\Lambda$ and in $\vartheta/f$; $\digamma_{\mathrm{qtc}}$ the radial curvature; $c_4,c_6,\dots$ dimensionless coefficients of order one fixed by the radial sector; $\Box_\Phi=\tilde\nabla_\Phi^{\natural}\tilde\nabla_\Phi$ the d'Alembertian; $j_\imath=f\partial_\imath\vartheta_{\mathrm{fld}}$ the shift current; $T_{\imath\jmath}$ the energy–momentum tensor; $k$ the momentum.

## The Load-Bearing Ideas

### 1. The action is a series in one invariant

The effective action is the most general functional of $\vartheta_{\mathrm{fld}}$ invariant under $\vartheta_{\mathrm{fld}}\mapsto\vartheta_{\mathrm{fld}}+\text{const}$, and each term is a power of the same invariant $X$, which is not a choice of basis: in four dimensions the symmetry fixes the series. The coefficient of $X$ is fixed by canonical normalization — it must be $\frac12$ for the standard kinetic term — while the rest are not fixed, being matching data. No mass term and no potential appear: a term $V(\vartheta_{\mathrm{fld}})$ would break the shift, and the shift is the nonlinear realization of the broken symmetry. The pairing is the real gradient norm, real because the phase is real; and if the field is written in the complex form the same answer comes out, the kinetic term $\lvert D\tilde\Xi\rvert^{2}$ carrying the phase's gradient and the radial field's. One scale and a tower of dimensionless numbers: $f$ has dimension of mass and is the only dimensionful quantity.

### 2. The variation: the free equation, corrected

For the two-derivative term alone, $\delta S=\int\mathrm d^{4}r\delta\vartheta_{\mathrm{fld}}\tilde\nabla_\Phi^{\natural}\tilde\nabla_\Phi\vartheta_{\mathrm{fld}}=0$ gives the massless wave equation $\Box_\Phi\vartheta_{\mathrm{fld}}=0$: the field propagates at the speed of light, has no mass and has one degree of freedom. The four-derivative term contributes a piece proportional to $\partial_\imath(X\partial_\imath\vartheta_{\mathrm{fld}})$, quartic in the field and vanishing on a plane wave at leading order, so the equation is the free one corrected by the derivative interactions; at leading order it is $\Box_\Phi\vartheta_{\mathrm{fld}}=0$, the massless equation the theorem guarantees. The interaction's vertex carries four derivatives, so a process with one extra Goldstone is suppressed by $k^{2}/f^{2}$ at the amplitude level. The sign check: for a plane wave $\vartheta_{\mathrm{fld}}=\vartheta_0\cos(k\cdot r)$ the energy density is positive and proportional to $k^{2}\vartheta_0^{2}/2$, and the pressure equals the energy density.

### 3. A shift, not a constraint

There is no constraint in the Dirac sense: one real field, one second-order equation, one degree of freedom, the canonical momentum invertible and no primary constraint. The shift symmetry is not a constraint but a symmetry realized nonlinearly — the field transforms by a constant, which is not a linear representation — and the nonlinear realization is forced because the symmetry is spontaneously broken, so it is not a symmetry of the vacuum and cannot act linearly on the field that parameterizes the vacuum manifold.

### 4. Every leg carries a derivative

Because the action contains only derivatives, every Goldstone leg in every amplitude carries a momentum factor, so an amplitude with an additional Goldstone of momentum $k$ is proportional to $k$ and vanishes as $k\to0$. This is the Adler zero and not an approximation: the statement is exact at each order in the derivative expansion, the leading term giving one power of $k$, the four-derivative term three, and so on. A symmetry broken at scale $f$ gives interactions weak at energies below $4\pi f$, because each interaction brings powers of $p/f$. What the structure does not give: the coefficients, the value of $f$, and what the underlying theory is — it gives the low-energy form of any theory with that breaking pattern.

### 5. The shift current is the order parameter

The shift symmetry gives $j_\imath=f\partial_\imath\vartheta_{\mathrm{fld}}$, whose conservation $\partial_\imath j_\imath=f\Box_\Phi\vartheta_{\mathrm{fld}}=0$ is the equation of motion; the current's normalization is the decay constant, which is why $f$ bears that name. Its matrix element is $\langle0\rvert j_\imath(0)\lvert\vartheta(k)\rangle=ifk_\imath$, the statement that the current creates the Goldstone with strength $f$. With the higher-derivative terms the current acquires corrections proportional to $c_4\partial_\imath X/f^{3}$. Translation invariance gives $T_{\imath\jmath}$, whose two-derivative part is traceless, so the leading theory is conformally invariant. There is no topological current, no second independent current beyond the shift's, and no central phase. Not claimed: reality does not buy a mass, even radiatively, since the shift protects it; does not fix $f$, which is measured; and does not fix $c_4$, a matching datum rather than a prediction.

## Five-Sentence Summary

1. The effective action is the most general shift-invariant functional of the phase, hence a series in the single derivative invariant $X$, with the $\frac12$ coefficient fixed by canonical normalization.
2. Its leading variation is the massless wave equation $\Box_\Phi\vartheta_{\mathrm{fld}}=0$, with the four-derivative term a quartic correction.
3. The shift is a nonlinearly realized symmetry and not a constraint; the canonical momentum is invertible and there is no primary constraint.
4. Every Goldstone leg carries a derivative, so an amplitude with an extra soft Goldstone vanishes with its momentum — the Adler zero, exact order by order.
5. The shift current $j_\imath=f\partial_\imath\vartheta_{\mathrm{fld}}$ has matrix element $ifk_\imath$, so $f$ is both the current's normalization and the expansion's scale.

## One-Sentence Version

Because the broken symmetry is realized as a constant shift, the Goldstone effective action can hold only derivatives, and that single structural fact yields the masslessness, the soft limit and the universality at once — with the coefficients and the scale $f$ supplied by matching rather than predicted.

## What This Simplification Omits

- The comparison of canonical and dimensional normalizations, the discussion of what reality does not buy, the open question on a biquaternionic form of the coefficient tower, the notation table and the further-reading list.

Kept: the claim; the symbol list; the derivative series with the shift argument; the variation with the sign check; the constraint statement; the derivative-count and Adler-zero argument; and the shift current with the not-claimed list.
