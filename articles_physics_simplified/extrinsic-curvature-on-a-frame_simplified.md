# __Extrinsic Curvature on a Frame (simplified)__

----> <a href="../articles_physics/extrinsic-curvature-on-a-frame.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The extrinsic curvature a boundary needs is two frame objects and one derivative — a unit normal leg, the projector that removes it, and the tangential derivative of the normal — and in this corpus it is cheap because vanishing torsion makes it symmetric and the unit norm makes its trace a plain divergence, $\sum_{\imath}\varepsilon_{\imath}\nabla_{\imath} n_{\imath}$, provided the unnormalised legs' lapse and scale factors are removed first.

**Symbols:** $\tilde E_{\Phi,\imath}$ the frame legs with Gram matrix $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$ and inverse $G_{\imath\jmath}$; $n_{\imath}$ the unit normal covector with $\sum_{\imath}\varepsilon_{\imath} n_{\imath} n_{\imath}=\epsilon$, $\epsilon=+1$ for a spacelike normal, $\varepsilon_{\imath}$ the signature signs; $\Theta_{\imath\jmath}=g_{\imath\jmath}-\epsilon n_{\imath} n_{\jmath}$ the tangential projector; $K_{\imath\jmath}=\sum_k\varepsilon_k\Theta_{\imath k}\nabla_kn_{\jmath}$ the extrinsic curvature, $K=\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} G_{\imath\jmath}K_{\imath\jmath}$ its trace; $\nabla$ the corpus derivative, $D_{\imath}$ the boundary-covariant derivative; $R^{(\Theta)}$ the boundary's intrinsic curvature, $R_{abcd}$ the ambient curvature; $h_{\imath\jmath}$ the induced Gram matrix, $M$ the mass, $f=1-2M/r$, $R$ a radius, $N$ a leg scale (lapse); $G$ Newton's constant, the light speed; $S_{\mathrm{GHY}}$ the Gibbons–Hawking–York term.

## The Load-Bearing Ideas

### 1. The two boundary objects the frame already has

A boundary is a level set of one coordinate, so the frame splits into a normal direction and three tangential ones; the frame already supplies both a normal leg — a leg or linear combination declared perpendicular to the boundary's tangent legs, of unit norm or rescaled to it — and a tangential projector, $\Theta_{\imath\jmath}=g_{\imath\jmath}-\epsilon n_{\imath} n_{\jmath}$ with $\sum_{\imath}\varepsilon_{\imath} n_{\imath} n_{\imath}=\epsilon$. Both are frame objects in the sense that matters: they are built from the Gram matrix, which is the frame, and from a choice of one leg direction, which the frame supplies because it has a distinguished time leg and three space legs. The projector is what makes the object exist at all: without a projection the derivative of the normal leg is a bilinear form on the full tangent space, and its trace would be the wrong trace.

### 2. The definition, and the two properties that come free

Define $K_{\imath\jmath}=\sum_k\varepsilon_k\Theta_{\imath k}\nabla_kn_{\jmath}$, the tangential derivative of the normal leg. Symmetry comes free: vanishing torsion gives $\nabla_kn_{\jmath}-\nabla_{\jmath} n_k=0$, and the projector is symmetric, so $K_{\imath\jmath}=K_{\jmath\imath}$ — the extrinsic curvature is a symmetric bilinear form on the boundary. The trace is a divergence, also free: because the normal has unit norm, $\sum_{\jmath}\varepsilon_{\jmath} n_{\jmath}\nabla_{\imath} n_{\jmath}=\frac12\nabla_{\imath}(\sum_{\jmath}\varepsilon_{\jmath} n_{\jmath} n_{\jmath})=0$, so $K=\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} G_{\imath,\jmath}K_{\imath,\jmath}=\sum_{\imath}\varepsilon_{\imath}\nabla_{\imath} n_{\imath}$. That identity is the whole practical content of the construction and why the object is cheap here: the corpus's derivative is a single flat operation, exact and pointwise.

### 3. Why $K$ is never used alone: the Gauss–Codazzi decomposition

Gauss: the intrinsic curvature of the boundary, computed from the induced Gram matrix $h$ and its own derivative, is the ambient curvature projected on the boundary plus a quadratic term in $K$, $R^{(\Theta)}_{\imath\jmath kl}=\sum\varepsilon_a\varepsilon_b\varepsilon_c\varepsilon_d\Theta_{\imath a}\Theta_{\jmath b}\Theta_{kc}\Theta_{ld}R_{abcd}+\epsilon(K_{\imath k}K_{\jmath l}-K_{\imath l}K_{\jmath k})$. Codazzi: the normal derivative of $K$ is not free but fixed by the ambient curvature's mixed components, $D_{\imath} K_{\jmath k}-D_{\jmath} K_{\imath k}=\sum\varepsilon_a\varepsilon_b\varepsilon_c\varepsilon_d\Theta_{\imath a}\Theta_{\jmath b}\Theta_{kc}n_dR_{abcd}$. Together they deliver the reason a boundary term built from $K$ alone cannot be arbitrary: Gauss ties the boundary's intrinsic scalar curvature to $K$ and the ambient curvature, so $K$ is the correct surface datum and not merely a convenient one.

### 4. Three values checked against closed forms

The construction was checked against closed forms rather than against itself.

| Boundary | Exact $K$ | Discrete divergence | Agreement |
| --- | --- | --- | --- |
| circle in the plane, $R=0.5$ | $1/R=2$ | $1.999999999996$ | $4\times10^{-12}$ |
| sphere in three dimensions, $R=0.5$ | $2/R=4$ | $3.999999999893$ | $1.1\times10^{-10}$ |
| Schwarzschild $r=\mathrm{const}$, $\theta=\pi/2$ | $\frac{1}{\sqrt f}\left(\frac2r-\frac{3M}{r^{2}}\right)$, $f=1-2M/r$ | compared at five radii | $1.8\times10^{-7}$ at $r=2.2M$; $3.4\times10^{-11}$ at $r=4.5M$; $1.8\times10^{-12}$ at $r=8M$ |

The factor two between the circle and the sphere is the number of tangential directions, and the two values differ by exactly that factor. The Schwarzschild agreement is not uniform in $r$, and the reason is the fixed difference step: the step is a fixed length while the curvature scale grows with $r$, so the scheme improves as the boundary recedes from the horizon; the outward normal of a large sphere in a weak field gives $2/r$ to leading order, as the sphere check requires, and the correction $-3M/r^{2}$ is the one that carries the mass. These are checks of the trace, not of the full tensor: the off-diagonal components of $K_{\imath\jmath}$ were not compared against a closed form, because no boundary in the corpus has a closed-form shear — the value that appears in the boundary term is verified, and the object that appears in its variation is not.

### 5. The normalisation trap

The corpus's legs carry lapse and scale factors: a leg is not normalised, the interval's $dr_t^{2}$ and the spatial scale factors sit inside the legs, so a leg pointing along the normal is $Nn$ with $N$ a function. The naive divergence is then wrong twice over: $\sum_a\varepsilon_a\nabla_a(Nn_a)=NK+\partial_nN$, so it is neither the trace nor a multiple of it, and dividing by $N$ leaves $K+\partial_n\ln N$, still wrong by an additive term. Measured on the flat circle at $R=0.5$, where $K=2$: a leg of norm $1.3$ gave $2.6$, thirty per cent high, and a leg of norm $1.5$ gave $3.0$, fifty per cent high; dividing by the norm cured the multiplicative error exactly and left $2.000000$ at both norms, but does not cure the additive term, which vanishes only when the norm is constant along the normal. The lesson is not that the check is delicate but that the corpus's own conventions guarantee the naive form fails, because every leg it writes carries a factor — and the error is invisible on a boundary where the lapse is constant and the leg normalised, which is every example in the literature and none in this corpus.

### 6. The induced Gram matrix, and what is built and what is not

The boundary term is $S_{\mathrm{GHY}}=(1/8\pi G)\int_\partial\sqrt{|\det h|}\,\epsilon K$, and the determinant under the root is that of the *induced* metric on the boundary, $h_{\imath\jmath}=\sum_{k,l}\varepsilon_k\varepsilon_l\Theta_{\imath k}\Theta_{\jmath l}g_{kl}$, three-dimensional for a four-dimensional region. Two determinants are therefore in play and the corpus has one: every volume element in the frame articles is $\sqrt{|\det G|}$, while the boundary term needs $\sqrt{|\det h|}$, and the decomposition $\det g=\epsilon\det h\cdot(\sum_{\imath}\varepsilon_{\imath} n_{\imath} n_{\imath})$ is the only thing connecting them. A fourth object is needed for corners: for a region whose boundary has a joint — a causal diamond, a stretched horizon — the smooth-boundary term is not enough. Built: the extrinsic curvature as a frame object from the Gram matrix and one leg direction, its symmetry from vanishing torsion, its trace as a divergence, and three values against closed forms. Not built: the off-diagonal components against a closed form, the induced Gram matrix as a named frame object with its own determinant and its relation to $\det G$, the joint term and the corner metric it needs, and the variation. The ordering is the trace, which the boundary term evaluates; the induced determinant, which it measures with; and the variation, which it contributes to the field equation — and that is where the chain stops, because the boundary's own Gram matrix is not one of the corpus's objects.

## What the Article Does Not Claim

It does not claim the coefficient of the boundary term is derived here: it is fixed by requiring the total variation to be a boundary integral of a total derivative, and the action article states and signs it. It does not claim the off-diagonal components of $K$ are verified: no boundary in the corpus has a closed-form shear. It does not claim the divergence of an unnormalised leg is the trace: it is $NK$ plus $\partial_nN$, and dividing by $N$ leaves an additive term. It does not claim the induced determinant is already a corpus object: $\sqrt{|\det h|}$ is not $\sqrt{|\det G|}$. It does not claim the variation or the joint term is built: both are owed.

## Five-Sentence Summary

1. A unit normal leg and the projector that removes it are both frame objects, and the projector is what makes a tangential derivative exist.
2. The extrinsic curvature is that tangential derivative, symmetric from vanishing torsion, with a trace equal to a plain divergence from the unit norm.
3. Gauss–Codazzi shows why $K$ is the correct boundary datum, since the boundary's intrinsic curvature is the projected ambient curvature plus a $K$-quadratic term.
4. Three closed-form checks agree to $4\times10^{-12}$, $1.1\times10^{-10}$ and between $1.8\times10^{-7}$ and $1.8\times10^{-12}$ depending on radius, and they test the trace only.
5. The normalisation trap makes the naive frame divergence wrong by a factor and an additive term, and the induced determinant, the joint term and the variation remain unbuilt.

## One-Sentence Version

The extrinsic curvature on a frame is the projected derivative of a unit normal leg — symmetric and divergence-traceable for free — and what blocks the boundary term is not its integrand but the boundary's own determinant, its corners and its variation.

## What This Simplification Omits

- The full Gauss–Codazzi derivation; the discrete scheme details; the summary and further reading.

Kept: the claim; the symbol list; the two boundary objects; the definition with symmetry and divergence trace; Gauss–Codazzi; all three checks with their numbers and the trace-only caveat; the normalisation trap with the measured errors; the GHY integrand, the two determinants, the corner object; everything built and unbuilt; every non-claim.
