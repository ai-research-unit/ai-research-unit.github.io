# __The Higgs Kinetic and Mass Pieces, and the Tadpole Condition That Fixes $v$ (simplified)__

----> <a href="../articles_physics/the-higgs-kinetic-and-mass-pieces-and-the-tadpole-condition-that-fixes-v.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The scalar contributes two quadratic pieces to the list,

$$
\mathcal{L}_h=\tfrac12\partial_{\imath} h\,\partial_{\imath} h-\tfrac12m_h^2h^2,
$$

and a condition that is not a piece: the coefficient of the term linear in $h$ vanishes. That condition is what fixes $v$ (the vacuum value), and it is why $v$ is derived from the potential's two parameters rather than added to them:

$$
m_h^2=2\varpi_{\mathrm{cpl}}v^2,\qquad v\bigl(\varpi_{\mathrm{cpl}}v^2-\mu^2\bigr)=0.
$$

A term linear in $h$ is a dimension-three invariant and would be in the list if present; it is absent not by accident of the potential but because the expansion point is the minimum — a reader who expands about any other point gets a tadpole piece and a different mass.

**The block.** These two rows are part of $\mathcal L_0$ in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

## The Load-Bearing Ideas

### 1. The two pieces, and their coefficients

| Piece | Coefficient | Where the coefficient comes from |
|---|---|---|
| $\tfrac12\partial_{\imath} h\,\partial_{\imath} h$ | $\tfrac12$ | fixed by the canonical commutator, in the normalisation that makes it $\tfrac12$ |
| $-\tfrac12m_h^2h^2$ | $\tfrac12$ with $m_h^2=2\varpi_{\mathrm{cpl}}v^2$ | the reality of $h$: one real field, one half |

The field $h$ is the one real component of the doublet that survives the gauge choice $G_\pm=G_{0}=0$. The factor $\tfrac12$ on the mass piece is the reality of $h$: the $Z$ mass piece carries the same fraction for the same reason, and the $W$ mass piece does not, because the charged field is complex.

The scalar has no partner piece because the doublet's other three components are the Goldstones: they have no kinetic piece in the list, being set to zero, and their degrees of freedom are the longitudinal polarisations of the three massive vectors — the scalar sector contributes two rows and not eight, since $4-3=1$ component survives.

### 2. The tadpole condition

One expansion gives three pieces and one constant:

$$
V(v+h)=-\frac{\varpi_{\mathrm{cpl}}v^4}{4}+\varpi_{\mathrm{cpl}}v^2h^2+\varpi_{\mathrm{cpl}}vh^3+\frac{\varpi_{\mathrm{cpl}}}{4}h^4.
$$

The linear term is zero by construction: with $V=-\mu^2H^\dagger H+\varpi_{\mathrm{cpl}}(H^\dagger H)^2$ and $H^\dagger H=\tfrac12(v+h)^2$, the coefficient of $h$ is $v(\varpi_{\mathrm{cpl}}v^2-\mu^2)$, and it vanishes exactly when $v^2=\mu^2/\varpi_{\mathrm{cpl}}$.

What the condition does: it converts two parameters of the potential into one parameter and one derived scale — the two parameters are $\mu^2$ and $\varpi_{\mathrm{cpl}}$, the derived scale is $v$, and the mass is $m_h^2=2\varpi_{\mathrm{cpl}}v^2=2\mu^2$. What the condition is not: it is not a piece of the list and it is not a prediction — it is the statement that the vacuum is the minimum, and it holds by the definition of the expansion point.

The constant term is the one row with no fields: $-\varpi_{\mathrm{cpl}}v^4/4$ is the vacuum energy density, of dimension zero, changing no vertex, and excluded from the list as the only candidate with no field content — its exclusion is why the scalar contributes two pieces and not three.

### 3. Why $v$ is derived

Two parameters, one scale, one mass: the potential has two numbers, the condition removes one combination leaving $v$, and the curvature at the minimum is the other leaving $m_h$ — two in and two out. The map is invertible both ways: given $(\mu^2,\varpi_{\mathrm{cpl}})$ the condition gives $v$ and the curvature gives $m_h$; given $(v,m_h)$ the relations give $\varpi_{\mathrm{cpl}}=m_h^2/(2v^2)$ and $\mu^2=m_h^2/2$, and neither direction loses information.

Why this matters for the whole list: every mass in the broken list carries $v$ — the two vector masses, the nine fermion masses, and every $hVV$ and $h\bar ff$ coupling — so a $v$ that were a free parameter would make the list look as though it had one more number than it does; the tadpole condition is what ties the scale to the potential's parameters and keeps the count at nineteen.

The Taylor coefficients tie the two pieces to the self-pieces: comparing the expansion gives $\varpi_{\mathrm{cpl}}v^2=\tfrac12m_h^2$, $\varpi_{\mathrm{cpl}}v=\lambda_3/3!$ and $\varpi_{\mathrm{cpl}}/4=\lambda_4/4!$, with $\lambda_3$ and $\lambda_4$ the cubic and quartic couplings, so the two self-couplings are functions of one number. The dimensions check — $\partial h\partial h$ and $m_h^2h^2$ both have dimension four — and the two rows are the fifth and sixth of the forty-seven.

## Five-Sentence Summary

1. The scalar contributes exactly two quadratic pieces, a kinetic term with coefficient $\tfrac12$ and a mass term with coefficient $\tfrac12$ and $m_h^2=2\varpi_{\mathrm{cpl}}v^2$.
2. The linear term in $h$ is absent because the expansion point is the minimum, and its vanishing, $v(\varpi_{\mathrm{cpl}}v^2-\mu^2)=0$, is a condition and not a piece.
3. That condition converts the potential's two parameters into one derived scale $v$ and one mass $m_h$, with the map to $(\mu^2,\varpi_{\mathrm{cpl}})$ invertible in both directions.
4. The constant term $-\varpi_{\mathrm{cpl}}v^4/4$ is vacuum energy, dimension zero and vertex-free, and its exclusion is why the scalar gives two rows and not three.
5. Because every broken-phase mass carries $v$, deriving the scale rather than adding it is what keeps the parameter count at nineteen.

## One-Sentence Version

Two quadratic scalar pieces plus a vanishing tadpole condition that derives $v$ from $\mu^2$ and $\varpi_{\mathrm{cpl}}$ — the condition being the statement that the expansion point is the minimum, which is why $v$ is a derived scale and not a twentieth parameter.

## What This Simplification Omits

- The summary, notation table, further reading, the eight numbered checks in their original numbering, and the cross-references to the Higgs-field, symmetry-breaking, completeness and coefficient articles.

Kept: the claim with both boxed displays; the condition-not-piece argument; the standing; both pieces with their coefficient origins and the $Z$-versus-$W$ comparison; the surviving-component identification with $G_\pm=G_{0}=0$; the two-rows-not-eight and $4-3=1$ statement; the full Taylor expansion; the tadpole coefficient with $v^2=\mu^2/\varpi_{\mathrm{cpl}}$; the two-in-two-out reading with $m_h^2=2\mu^2$; the not-a-prediction caveat; the vacuum-energy constant with its dimension-zero and no-vertex reasons; the invertible map in both directions including $\varpi_{\mathrm{cpl}}=m_h^2/(2v^2)$ and $\mu^2=m_h^2/2$; the every-mass-carries-$v$ argument and the count of nineteen; the three Taylor coefficient identities with $\lambda_3/3!$ and $\lambda_4/4!$; the dimension check; and the row numbering.
