# __Fermion Masslessness Above $M_{\mathrm{VR}}$: One Coefficient Set to Zero, Four Dirac Masses, and One Ratio Preserved (simplified)__

----> <a href="../articles_physics/fermion-masslessness-above-m-vr-one-coefficient-set-to-zero-four-dirac-masses-and-one-ratio-preserved.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The phase's fermions are massless because one coefficient is written as zero. The group admits the mass term — $\mathbf4\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1$ contains a singlet — the phase has no chiral symmetry to forbid it, and no vacuum exists at this scale to make it through the Yukawa coupling. The zero is a fixed point of the renormalisation flow and the reason the ratio $3:1:1:1$ below the restructuring is exact.

| question | answer |
|---|---|
| is the mass term allowed? | yes: one singlet in $\mathbf4\otimes\bar{\mathbf4}$ |
| is it written? | no: the coefficient is zero |
| what forbids it? | nothing in $\mathrm{SU}(4)$ |
| what keeps it zero? | the bilinear is unique, so the mass renormalises multiplicatively |
| what does the zero buy? | one exact ratio and one parameter |

## The Load-Bearing Ideas

### 1. One singlet, and it is the trace

A mass contracts two fermions to a Lorentz scalar, so it needs a singlet in the product of the representations the two fermions carry. Three products, one singlet:

| product | decomposition | singlet? |
|---|---|---|
| $\mathbf4\otimes\mathbf4$ | $\mathbf{10}\oplus\mathbf6$ | no |
| $\bar{\mathbf4}\otimes\bar{\mathbf4}$ | $\bar{\mathbf{10}}\oplus\bar{\mathbf6}$ | no |
| $\mathbf4\otimes\bar{\mathbf4}$ | $\mathbf{15}\oplus\mathbf1$ | **yes** |

The dimensions check it without a table of representations: $4\times4=16=10+6$ and $16=15+1$. No Majorana mass is available, because a singlet would need a $\mathbf4$ paired with a $\mathbf4$; the only mass is the Dirac one, and its invariant is $\delta^{\alpha}{}_{\beta}$, so

$$
m\,\bar\xi_\alpha\xi^\alpha+\text{h.c.}
$$

The sum over the quartet index is forced. A mass matrix carrying the adjoint index would contract $\bar\xi T_a\xi$, which is not a singlet, so the mass is proportional to the identity in the quartet index: **one number, the same on the four lines, and no component of the fifteen in it.**

### 2. Exactly one bilinear of dimension three

A fermion has dimension $\tfrac32$, so two fermions with no derivative have dimension three, and the Lorentz-scalar options are $\bar\xi\xi$ and $\bar\xi\mathsf{V}_{\mathrm{vol}}\xi$, which differ by a chiral rotation of the fields. The tensor $\bar\xi S_{\imath\jmath}\xi$ carries two Lorentz indices and is not a mass; it needs a field strength, which makes it dimension five. So the mass is the unique gauge-invariant fermion bilinear of dimension three — the same closure-of-the-list count the corpus applies to the whole density.

### 3. Nothing forbids it, because the content is vector-like

Under $\xi\mapsto U\xi$ and $\bar\xi\mapsto\bar\xi U^{\dagger}$,

$$
\bar\xi_\alpha\xi^\alpha\mapsto\bar\xi_\alpha\bigl(U^{\dagger}U\bigr)^{\alpha}{}_{\beta}\xi^{\beta}=\bar\xi_\alpha\xi^\alpha ,
$$

so the term is invariant under the group and under its local version. A chiral theory would forbid it outright, the left-handed and right-handed fields sitting in inequivalent representations with no invariant contraction; here the content is four copies of $\mathbf4\oplus\bar{\mathbf4}$, vector-like, so each $\mathbf4$ has its $\bar{\mathbf4}$ beside it.

The contrast with the connections is the whole difference of kinds. The vector mass is also a group singlet, and it dies because the local shift contributes a term linear in $A_{a,\imath}$ that no quadratic cancels. A fermion transforms homogeneously, so there is no shift and no obstruction. **Nothing in $\mathrm{SU}(4)$ forbids the fermion mass, and nothing in the phase requires it**: the zero is a declaration of the ledger.

### 4. Three reasons for the zero, of three strengths

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The observed spectrum.** At the one-sided bound $M_{\mathrm{VR}}\gtrsim8.17\times10^{-15}$ the phase's own scale is $4.9\times10^{8}$ electron masses. A mass there is nine orders above the observed fermions; setting $m=0$ costs one number, tuning it to a part in $10^9$ costs a coincidence.
**The single source of mass.** The Yukawa $\bar\xi\Xi\xi$ is the only other channel, and it contributes nothing at $\langle\Xi\rangle=0$. So the phase has two independent zeros, one a coefficient and one a property of the phase, and exactly one source of fermion mass, downstream.
**The ratio.** Below the restructuring the masses are $m_\alpha=yvD_\alpha$ with $D=\operatorname{diag}(-3,1,1,1)$. A bare mass adds to all four equally, giving $-3yv+m$ and $yv+m$ three times, hence

$$
\frac{m_\ell}{m_q}=\left|\frac{3yv-m}{yv+m}\right| ,
$$

a function of an unmeasured ratio. At $m=0$ it is the number $3$; at $m=0.2\,yv$ it is $2.8/1.2=2.33$.

### 5. The zero stays zero, and the reason is not a symmetry

The mass is the coefficient of the only dimension-three bilinear, so it cannot mix with anything and renormalises multiplicatively:

$$
\frac{dm}{d\ln\mu}=\gamma_m\,m,\qquad \gamma_m=\gamma_m(g_4,y),
$$

so $m=0$ is a fixed point: a zero written at one scale is zero at every scale. The warrant is uniqueness of the operator, not a symmetry — and it is exactly what would fail if a gauge-singlet fermion were added, bringing a second dimension-three operator with it.

The Yukawa cannot generate a mass either. The diagram needs a scalar tadpole and is proportional to $\langle\Xi\rangle$; the potential is declared even in $\Xi$ with its minimum at the origin, so the tadpole vanishes. At $\langle\Xi\rangle=0$ the operator $y^2\bar\xi\Xi\Xi\xi$ is a four-fermion interaction. And no condensate substitutes for one: the phase declares no $\langle\bar\xi\xi\rangle\neq0$.

**Weaker than forbidden, stronger than unprotected.** A chiral gauge symmetry would forbid the operator; here it exists and its coefficient is a fixed point. The difference shows at the matching scale, where a UV completion can set the coefficient to anything.

### 6. What the zero buys, and what it costs

**Buys.** The ratio $3:1:1:1$ is exact, since the entries of $D$ are integers, and a deviation would be a measurement of $m/(yv)$. One complex Yukawa number, so the mass matrix is diagonal in the same basis everywhere: no mixing matrix, no $CP$ phase, one parameter.

**Costs.** The phase has no chiral symmetry, so its world is parity-symmetric; a vector-like sector cannot produce a parity-odd rate and $C$ is a symmetry of the content. The zero does not add to that — the phase would be parity-symmetric with or without $m$ — and it says nothing about how heavy the fermions are below the line.

### 7. The masslessness is not inherited

| stage | fermion mass | what sets it |
|---|---|---|
| above $M_{\mathrm{VR}}$ | $0$ | $m=0$ and $\langle\Xi\rangle=0$ |
| below $M_{\mathrm{VR}}$ | $3v|y|$ and $v|y|$ | $\langle\Xi\rangle=v\operatorname{diag}(-3,1,1,1)$ |

So the phase's statement is scoped, and the scope is the line. Below it the same coupling makes four masses in the ratio the zero was protecting, and the measurement rejects $m_\ell=3m_q$: $m_e/m_d=0.109$ against $3$, a factor of about $27$.

The comparison with a chiral unification is a table, and it is why two theories can both be massless above their scale without saying the same thing:

| | this phase, $\mathrm{SU}(4)$ | Pati–Salam |
|---|---|---|
| content | $\mathbf4\oplus\bar{\mathbf4}$, vector-like | $(\mathbf4,\mathbf2,\mathbf1)\oplus(\bar{\mathbf4},\mathbf1,\mathbf2)$, chiral |
| bare bilinear | allowed, declined by hand | forbidden by the two weak factors |
| parameters | one complex number | three matrices |
| above the scale | massless | massless |
| below the scale | massive, ratio $3:1:1:1$ | massive, ratios fitted |

Both are massless above and massive below. The difference is the number of parameters that survive: one here, three there. That is why the falsification here is sharp and the one there is not.

## Five-Sentence Summary

1. The fermion mass term exists: $\mathbf4\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1$ has one singlet, it is the trace $\delta^{\alpha}{}_{\beta}$, and the mass it builds is one number, the same on the four lines, with no adjoint component.
2. Nothing in $\mathrm{SU}(4)$ forbids it, because the content is vector-like, so the masslessness of the four Dirac fields is a coefficient written as zero and not a theorem like the fifteen connections' zero.
3. Three reasons support the zero, of different strengths: the observed spectrum sits nine orders below the phase's scale, the Yukawa is inert at $\langle\Xi\rangle=0$ so mass has a single downstream source, and the ratio $3:1:1:1$ is exact only at $m=0$, since a bare mass turns it into $|(3yv-m)/(yv+m)|$.
4. The zero stays zero: $\bar\xi\xi$ is the only dimension-three bilinear, so the mass renormalises multiplicatively and $m=0$ is a fixed point, while the Yukawa cannot generate a mass without a tadpole and the even minimum supplies none — weaker than forbidden, stronger than unprotected.
5. The zero buys one exact ratio and one parameter at the cost of a phase with no chiral symmetry, and it is not inherited: below $M_{\mathrm{VR}}$ the same coupling makes four masses, which the measurement rejects by a factor of about $27$.

## One-Sentence Version

The four Dirac fermions are massless above $M_{\mathrm{VR}}$ because one invariant coefficient is set to zero — the singlet in $\mathbf4\otimes\bar{\mathbf4}$ exists and nothing forbids it, the zero is a fixed point of the mass anomalous dimension, and it is what makes the ratio $3:1:1:1$ below the line exact.

## What This Simplification Omits

- The introduction's status paragraph and its statement of the strongest objection, the section on what the group permits read at length, the subsection headings of the three reasons, the longer discussion of the matching scale, the checks list, and the summary, notation table and further reading.

Kept: the claim and the question-and-answer table; the three products with their decompositions; the uniqueness of the dimension-three bilinear with the tensor excluded; the invariance and the vector-like reason; the three reasons with both numbers; the fixed-point and tadpole arguments with their limiting case; what the zero buys and costs; the two-stage table, the factor $27$, and the Pati–Salam comparison.
