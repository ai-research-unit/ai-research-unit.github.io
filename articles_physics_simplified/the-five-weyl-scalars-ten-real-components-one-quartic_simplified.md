# __The Five Weyl Scalars: Ten Real Components, One Quartic (simplified)__

----> <a href="../articles_physics/the-five-weyl-scalars-ten-real-components-one-quartic.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The ten real components of the trace-free Weyl tensor reorganise exactly into five complex Weyl scalars, $\tilde{Ξ}_0,\dots,\tilde{Ξ}_4$, which are the components of a totally symmetric fourth-rank spinor in $\mathrm{sym}^{4}S$; the algebra hosts that space but does not determine which element a spacetime produces, and the scalars' vanishing pattern is the multiplicity pattern of one binary quartic, which is the Petrov type.

**Symbols:** $C_{abcd}$ the Weyl tensor (trace-free part of the Riemann tensor, with $C_{abcd}=-C_{bacd}=-C_{abdc}=C_{cdab}$ and the first Bianchi identity), ten real components; $l,n,m,\bar m$ the null tetrad legs with $l\cdot n=-1$, $m\cdot\bar m=+1$, $\sigma=\sqrt2\,i$, $l=\sigma\tilde\Pi_{\mathrm{id},1}$, $n=\sigma\tilde\Pi_{\mathrm{id},2}$, $m=\sigma x$, $\bar m=\sigma y$; $\tilde{Ξ}_{0},\dots,\tilde{Ξ}_{4}$ the five complex Weyl scalars; $S$ the two-dimensional spinor module, $o,o'$ its dyad elements ($0$ and $1$ in indices), $\mathrm{sym}^{4}S$ the totally symmetric fourth-rank spinors, $\varrho_{\mathrm{ifm}}$ the tetrad Gram matrix; $A>0$ the boost scale, $\theta_{\mathrm{cen}}$ the real spin phase, $z\in\mathbb C$ a null-rotation parameter; $q(x)$ the binary quartic, $x$ the ratio of dyad elements; $PND$ a principal null direction.

## The Load-Bearing Ideas

### 1. The five scalars, by contraction

The Weyl tensor is the part of the curvature the field equations do not fix at a point: the trace-free part of the Riemann tensor, ten real components, carrying the tidal and gravitational-wave content and vanishing identically in conformally flat spacetime. Its five complex scalars are the contractions of the tetrad legs into it: $\tilde{Ξ}_0=\sum C_{abcd}l_am_bl_cm_d$, $\tilde{Ξ}_1=\sum C_{abcd}l_an_bl_cm_d$, $\tilde{Ξ}_2=\sum C_{abcd}l_am_b\bar m_cn_d$, $\tilde{Ξ}_3=\sum C_{abcd}l_an_b\bar m_cn_d$, $\tilde{Ξ}_4=\sum C_{abcd}\bar m_an_b\bar m_cn_d$, with an overall sign that is convention-dependent. The index structure fixes the boost weights below, and which legs appear in which scalar is the part of the convention that matters.

### 2. The bijection is exact, verified by rank

With the antisymmetries and the pair symmetry there are $21$ independent pair-components; the first Bianchi identity imposes one independent condition and trace-freeness ten, leaving $21-11=10$. The map sending such a tensor to the five complex contractions was computed on that ten-dimensional space and found to have rank ten over $\mathbb R$ — equivalently rank five over $\mathbb C$ — so the five complex scalars are exactly the ten real components reorganised, and no information is lost.

### 3. The spinorial form, and the gap

The self-dual part of the Weyl tensor is the totally symmetric fourth-rank spinor $\tilde{Ξ}_{ABCD}\in\mathrm{sym}^{4}S$, whose five independent components are the scalars, $\tilde{Ξ}_0=\tilde{Ξ}_{0000}$, $\tilde{Ξ}_1=\tilde{Ξ}_{0001}$, $\tilde{Ξ}_2=\tilde{Ξ}_{0011}$, $\tilde{Ξ}_3=\tilde{Ξ}_{0111}$, $\tilde{Ξ}_4=\tilde{Ξ}_{1111}$, with index $0$ the dyad element $o$ and $1$ the element $o'$; since $S$ is two-dimensional, $\mathrm{sym}^{4}S$ has dimension $\binom{2+4-1}{4}=5$, matching the count, and the anti-self-dual part is the complex conjugate spinor. The gap: the framework hosts $\mathrm{sym}^{4}S$ because it hosts $S$, but the Weyl tensor is an external rank-four object, and nothing in the algebra determines it — the algebra does not produce the spinor a given spacetime has.

### 4. Weights, and why the extreme scalars are the meaningful ones

The tetrad is defined up to the six-parameter local Lorentz group, and the scalars transform by their index structure; splitting off the two-parameter boost–spin subgroup, $l\mapsto Al$, $n\mapsto A^{-1}n$, $m\mapsto e^{i\theta_{\mathrm{cen}}}m$, $\bar m\mapsto e^{-i\theta_{\mathrm{cen}}}\bar m$ with $A>0$, preserves $l\cdot n=-1$ and $m\cdot\bar m=+1$, and gives $\tilde{Ξ}_\imath\mapsto A^{2-k}\exp(i(2-k)\theta_{\mathrm{cen}})\tilde{Ξ}_\imath$, $k=0,\dots,4$. The exponent $2-k$ is both the boost weight and the spin weight — the two coincide for the Weyl scalars — giving the five weights $2,1,0,-1,-2$; a general Weyl tensor and the explicit tetrad confirmed the ratio $\tilde{Ξ}_{k}/\tilde{Ξ}_\imath=A^{2-k}\exp(i(2-k)\theta_{\mathrm{cen}})$ for every $k$ from $0$ to $4$. The group acts diagonally in the boost direction, so the weight is the exponent of that diagonal action, which is what "definite weight" means, and it explains why a statement that a scalar vanishes is meaningful only up to the group. The null rotations complete the group: $l\mapsto l$, $m\mapsto m+\bar zl$, $\bar m\mapsto\bar m+zl$, $n\mapsto n+zm+\bar z\bar m+|z|^{2}l$, which again preserves the normalisation, and under it $\tilde{Ξ}_0$ is invariant — forced by the index structure, since $\tilde{Ξ}_0$ contains $l$ twice; the two extreme scalars' invariance is what makes the principal-null-direction conditions properties of a null direction rather than of a tetrad.

### 5. Petrov types as the vanishing pattern of one quartic

With $k_A=o_A+xo'_A$, the quartic $q(x)=\sum\tilde{Ξ}_{ABCD}k_Ak_Bk_Ck_D=\tilde{Ξ}_0+4x\tilde{Ξ}_1+6x^{2}\tilde{Ξ}_2+4x^{3}\tilde{Ξ}_3+x^{4}\tilde{Ξ}_4$ encodes the type: the root $x=0$ represents the null direction $l$ (the spinor $o$), and the vanishing of $q$ and its derivatives at $x=0$ says $l$ is a repeated principal null direction. Thus $\tilde{Ξ}_0=0$ means $l$ is a PND, $\tilde{Ξ}_0=\tilde{Ξ}_1=0$ a double PND, $\tilde{Ξ}_0=\tilde{Ξ}_1=\tilde{Ξ}_2=0$ a triple PND, and all four vanishing a quadruple PND; the four roots of the quartic are the four principal null directions counted with multiplicity.

| Type | Multiplicities | Principal null directions | Canonical form with $l$ repeated |
| --- | --- | --- | --- |
| I | $1+1+1+1$ | four distinct | $\tilde{Ξ}_0=0$; with $n$ also a PND, $\tilde{Ξ}_0=\tilde{Ξ}_4=0$ |
| II | $2+1+1$ | one double, two simple | $\tilde{Ξ}_0=\tilde{Ξ}_1=0$ |
| D | $2+2$ | two double | $\tilde{Ξ}_0=\tilde{Ξ}_1=\tilde{Ξ}_3=\tilde{Ξ}_4=0$, $\tilde{Ξ}_2\neq0$ |
| III | $3+1$ | one triple, one simple | $\tilde{Ξ}_0=\tilde{Ξ}_1=\tilde{Ξ}_2=0$ |
| N | $4$ | one quadruple | $\tilde{Ξ}_0=\tilde{Ξ}_1=\tilde{Ξ}_2=\tilde{Ξ}_3=0$, $\tilde{Ξ}_4\neq0$ |
| O | — | none (conformally flat) | all $\tilde{Ξ}_\imath=0$ |

Two conventions are at work and must be separated: the type — the multiplicity pattern — is invariant, while the canonical vanishing list is not, since it depends on which principal null direction is aligned with $l$; if $n$ is the repeated direction the roles are exchanged by $\tilde{Ξ}_\imath\leftrightarrow\tilde{Ξ}_{4-k}$, consistent with the weights, and the pattern is stable under the residual boost–spin and null-rotation freedoms that preserve the alignment, which is why "the type" is well defined though the individual scalars are not. The framework does not derive the classification and does not need to: it is the multiplicity theory of the quartic, which lives in $\mathrm{sym}^{4}S$, and that space is hosted; what the algebra cannot do is produce the quartic for a given spacetime.

## What the Article Does Not Claim

It does not claim the algebra determines the Weyl tensor or produces the spinor a spacetime has: it hosts $\mathrm{sym}^{4}S$, nothing more. It does not claim the five scalars are independent of convention: the overall sign is convention-dependent, and the canonical vanishing list depends on which PND is aligned with $l$. It does not claim the individual scalars are invariant under the tetrad group: only the type is. It does not claim the classification is derived by the framework: it is the multiplicity theory of the quartic, hosted but not produced. It does not claim a field-equation content for the Weyl tensor: it is the part the field equations do not fix at a point.

## Five-Sentence Summary

1. The Weyl tensor's ten real components become five complex scalars by contraction with the null tetrad.
2. The map is an isomorphism of rank ten over $\mathbb R$, equivalently five over $\mathbb C$, so nothing is lost.
3. The scalars are the components of a $\mathrm{sym}^{4}S$ spinor, which the algebra hosts but does not determine.
4. Under boost and spin they carry weights $2,1,0,-1,-2$, and the two extreme scalars are invariant under null rotations.
5. Their vanishing pattern is the multiplicity pattern of a binary quartic, giving the Petrov types, with the type invariant and the vanishing list conventional.

## One-Sentence Version

The ten Weyl components are exactly five complex scalars, the components of a $\mathrm{sym}^{4}S$ spinor whose quartic's root multiplicities are the Petrov type, all hosted by the algebra though not determined by it.

## What This Simplification Omits

- The explicit parametrisation of the general Weyl tensor used for the rank check; the spinor-image details of the anti-self-dual part; the notation table and further reading.

Kept: the claim; the symbol list; the five contractions; the $21-11=10$ rank check; the $\mathrm{sym}^{4}S$ dimension and the gap; the weight law with the verification and the null rotations; the quartic, the PND ladder, the full Petrov table and the two-conventions warning; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
