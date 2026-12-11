# __Twistor Theory and Biquaternions (simplified)__

----> <a href="../articles_physics/twistor-theory-and-biquaternions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Twistor space and the biquaternion algebra share the same spinor foundation — $T=S\oplus\bar S$ is exactly the Dirac module $\Delta_\Phi$ — but they are different module structures on $\mathbb C^{4}$, twistor space has no product, and the two programmes diverge in group, in what complexification means and in what the equations are for: the honest agreement is the null cone, not an identification.

**Symbols:** $T\cong\mathbb C^{4}$ twistor space with $Z=(\omega_A,\pi_{\bar A})$, $A,\bar A\in\{0,1\}$, $\omega$ left-handed and $\pi$ right-handed two-spinors, $\mathbb{PT}=\mathbb{CP}^{3}$ projective twistor space; $S=\mathbb C^{2}$ the left-handed Weyl module, $\bar S$ its conjugate, $S^{*}$ the dual, $\Delta_\Phi$ the Dirac module; $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ the biquaternion algebra, $\tilde Q$ an element, $\tilde U\in SL(2,\mathbb C)$ with image $A$, $\tilde Q^{*}$ conjugation, $\tilde Q^{\natural}$ the natural adjoint; $\langle\tilde Q\rangle_{\natural}=\sum_\imath Q_\imath^{2}=\det\mathsf M_2(\tilde Q)$ the biquaternion norm; $h$ the Hermitian form of inertia $(2,2)$, $x_{A\bar A}$ a point of complexified Minkowski space, $\det(x-y)$ the interval, $\varepsilon_{\bar A\bar B}$ the invariant spinor form, $p_{A\bar A}=\bar\pi_A\pi_{\bar A}$ a null momentum; $\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$ the reduced biquaternions with characters $(\digamma_{\mathrm{chr}},\imath)$ and idempotents $\Pi_\pm=\frac12(1\pm j)$; $\varepsilon$ the spinor-module invariant form; $i$ the scalar imaginary of $\mathbb B$ versus the twistor's $i$.

## The Load-Bearing Ideas

### 1. The shared foundation is the Dirac module

The corpus's spinor article develops $\mathbb B\cong M_2(\mathbb C)$, its unique simple module $S=\mathbb C^{2}$ and the Dirac module; every one of those objects is a twistor-theory object, and this is the honest common ground: $T=S\oplus\bar S=(\frac12,0)\oplus(0,\frac12)=\Delta_\Phi$. A twistor is a Dirac spinor on which the conformal group, not merely the Lorentz group, acts; the extra structure distinguishing a twistor from a Dirac spinor is the incidence relation and the Hermitian form. Both programmes therefore start from the same representation-theoretic fact and inherit the same kinematics of the double cover.

### 2. Three module structures on the same $\mathbb C^{4}$

| Space | Action of $SL(2,\mathbb C)$ | Isomorphism class |
| --- | --- | --- |
| $\mathbb B$ | left multiplication, $\tilde Q\mapsto\tilde U\tilde Q$ | $S\oplus S=(\frac12,0)\oplus(\frac12,0)$ |
| $\mathbb B$ | conjugation, $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ | $S\otimes\bar S=(\frac12,\frac12)$ |
| $T$ | fundamental representation of $SU(2,2)$, restricted | $S\oplus\bar S=(\frac12,0)\oplus(0,\frac12)=\Delta_\Phi$ |

It is tempting to identify the two four-dimensional complex spaces and say twistor space "is" the algebra, but the table forbids it: the first line is the algebra as a module over itself, the second is the vector representation carried by the material sector $\mathbb B_\Phi$, and the third is the twistor (Dirac) module. The third line's concrete form is $\omega\mapsto A\omega$ and $\pi\mapsto(A^{\dagger})^{-1}\pi$, the second factor being the conjugate defining representation in disguise, since $(A^{\dagger})^{-1}=\epsilon\bar A\epsilon^{-1}$; under $SU(2,2)$ this becomes the conformal action. A caution about the symbol $i$: in the framework $i$ is the scalar imaginary of $\mathbb B$, whose appearance in the time coordinate $ir'_t$ is what makes the signs Lorentzian, while in the incidence relation $i$ is a fixed numerical factor — the two are not the same object.

### 3. Why two spaces: parity and incidence

The pair $S\oplus\bar S$ is usually read as the two values, which is correct but incomplete, because two different reasons produce it. The first is parity: $S=(\frac12,0)$ and $\bar S=(0,\frac12)$ are the two inequivalent conjugate representations, and parity and complex conjugation exchange them. The second is incidence: in the twistor programme the two components are of opposite chirality but are not two independent chiral fields — the second is the dual of the first, so $T\cong S\oplus S^{*}$, the same splitting because $S^{*}\cong\bar S$. The incidence relation $\omega_A=i\sum_{\bar A}x_{A\bar A}\pi_{\bar A}$ then has a mechanical reading: the co-spinor $\pi$ fixes the null four-momentum of the ray, $p_{A\bar A}=\bar\pi_A\pi_{\bar A}$. The Hermitian form is the pairing of the two spaces, crosswise — the $\omega$ of one twistor with the $\pi$ of the other and vice versa — with matrix $\begin{pmatrix}0&I_2\\ I_2&0\end{pmatrix}$ and eigenvalues $+1,+1,-1,-1$, complex inertia $(2,2)$, and inertia $(4,4)$ on the underlying real space. The two reasons coincide because in four dimensions with the $\varepsilon$ form $S^{*}\cong\bar S$: the dual of a left-handed spinor is right-handed.

### 4. No product on twistor space

An algebra is a vector space with a product; twistor space has the vector space and not the product — no product $T\times T\to T$ is defined or used, and there is no unit. Four operations do the work a product does elsewhere, and none multiplies two twistors into a twistor: the tensor product $S\otimes\bar S$, which is the vector representation $(\frac12,\frac12)$ and the tangent space of spacetime, a product of two spinor spaces rather than of twistors; the exterior square $\wedge^{2}T$, where a decomposable bivector $Z\wedge W$ determines a point of the Klein quadric in $\mathbb P(\wedge^{2}T)$, complexified compactified Minkowski space; the incidence composition $\omega=ix\pi$, which is an off-diagonal action of the space of $2\times2$ matrices, external to $T$; and the pointwise product of holomorphic functions, since the nonlinear graviton and the Ward correspondence deform the complex structure and the deformed object is a sheaf of algebras of functions. The bivector statement was checked: for two points $x,y$, the lines $L_x,L_y\subset\mathbb{PT}$ meet in a nonzero twistor exactly when $\det(x-y)=0$, verified on a hundred random pairs. So every comparison in the article is of modules, of groups or of null structures; none can be a comparison of products, and the absence is not a gap in twistor theory but its design.

### 5. The reduced biquaternions as a module, and the null cone

The reduced biquaternions $\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$ act on a twistor as $(\digamma_{\mathrm{chr}},\imath)\cdot(\omega,\pi)=(\digamma_{\mathrm{chr}}\omega,\imath\pi)$; on invertible elements with $\digamma_{\mathrm{chr}}\mu\neq0$ this is a two-dimensional torus of independent rescalings, and on projective twistor space only the ratio survives. Verified on a hundred random elements and vectors: additivity holds to $2\times10^{-15}$, the idempotent relations $\Pi_+^{2}=\Pi_+$, $\Pi_-\Pi_+=0$, $\Pi_++\Pi_-=1$ hold, and the action is injective. What is absent: for every $y\in\mathbb B_{\mathrm{red}}$ both off-diagonal blocks vanish, $\Pi_-y\Pi_+=\Pi_+y\Pi_-=0$, so the algebra cannot move a twistor from one value to the other; and the same holds for the full algebra, where $\mathbb B\cong\mathrm{End}(S)$ acts on $T=S\oplus\bar S$ without mixing the factors. The caveat: as bare complex vector spaces $T\cong\mathbb C^{4}\cong\mathbb B_{\mathrm{red}}\oplus\mathbb B_{\mathrm{red}}$ is trivial, so the content is in the module structures, not the dimensions. The one substantive geometric agreement is the null cone: on the biquaternion side the norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_\imath Q_\imath^{2}=\det\mathsf M_2(\tilde Q)$ is the light cone, and on the twistor side the same projective space and spinor lines carry the metric through incidence; but the quadrics are different objects, the biquaternion norm being a symmetric plain bilinear form where the twistor's is Hermitian of inertia $(2,2)$, and the null directions projectivise to the celestial two-sphere $S^{2}=\mathbb{CP}^{1}$.

### 6. Where the aims diverge

The differences are not algebraic errors on either side but differences in purpose. Group: twistor theory is conformally invariant, with the fifteen-dimensional conformal group $SO(2,4)$ realised linearly on $T$ by $SU(2,2)$, of which the Lorentz group is the six-dimensional subgroup preserving a chosen point. Complexification: the framework's observable sector $\mathbb B_\Phi$ is real — imaginary scalar part $ir'_t$, real spatial part — and its complex structure is a physical object, whereas the twistor programme complexifies spacetime outright. Field equations: the framework writes wave equations in the algebra, the biquaternion Maxwell and Dirac equations with mass terms, at a point of $\mathbb B_\Phi$ or of $\mathbb B$, while twistor theory's deepest result, the nonlinear graviton, reduces half-flat Ricci-flat complex spacetimes to deformed twistor spaces. So the framework's representation theory contains the twistor's module but not its programme: no self-duality reduction, no deformed complex structure, no conformal linearisation of the metric content.

## What the Article Does Not Claim

It does not claim twistor space is the biquaternion algebra: they are different modules on the same $\mathbb C^{4}$. It does not claim twistor space has a product: it has none, by design. It does not claim the two null cones are the same quadric: one is symmetric, one Hermitian. It does not claim the reduction is a defect for the reduced case: the full algebra does not mix chiral values either. It does not claim the programmes are equivalent: the groups, the complexification and the equations differ. It does not claim the framework reproduces the nonlinear graviton or the Ward correspondence.

## Five-Sentence Summary

1. Twistor space $T=S\oplus\bar S$ is exactly the biquaternion framework's Dirac module, which is the honest common ground.
2. The two spaces are different module structures on the same $\mathbb C^{4}$ — left multiplication, conjugation, and the fundamental $SU(2,2)$ action — so they are not the same object.
3. The pair's two factors arise from parity and from incidence, with $T\cong S\oplus S^{*}$ and the crosswise Hermitian form of inertia $(2,2)$ complex and $(4,4)$ real.
4. Twistor space carries no product; four other operations, including the exterior square checked on a hundred random pairs, do the work instead.
5. The reduced biquaternions act by independent rescalings with additivity to $2\times10^{-15}$ but cannot mix chiral values, the null cone is the one real agreement, and group, complexification and field equations diverge.

## One-Sentence Version

Twistor space and the biquaternion algebra share the Dirac module and the null cone but are different structures — no product on the twistor side, no chirality mixing on the algebra side, and different groups and purposes.

## What This Simplification Omits

- The spinor-module article's derivations; the two further senses of *twistor*; notation and further reading.

Kept: the claim; the symbol list; the shared module; the three-module table with the $i$ caution; parity and incidence with the crosswise form; the four operations and the hundred-pair check; the reduced-biquaternion action with $2\times10^{-15}$ and the idempotents; the null-cone agreement and the $S^{2}$ reading; the three divergences; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
