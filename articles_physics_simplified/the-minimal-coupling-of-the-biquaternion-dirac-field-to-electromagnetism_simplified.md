# __The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism (simplified)__

----> <a href="../articles_physics/the-minimal-coupling-of-the-biquaternion-dirac-field-to-electromagnetism.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Replacing the gradient in the free biquaternion Dirac equation by the covariant derivative $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi ie\tilde A_\Phi$ by left multiplication gives a pair that is exactly covariant massive as well as massless, but the one bilinear the algebra naturally offers as the electromagnetic source — $i\tilde\Xi\tilde\Xi^{*}$ — is invariant and in the right sector and yet not conserved on solutions, so which object the conserved interaction current is remains open, and an external identity fixes the mixed invariant only on the solution set.

**Symbols:** $\tilde\Xi$ one element of $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ (eight real numbers), $\tilde\Xi_R,\tilde\Xi_L$ its two parts; $\natural$ the quaternion conjugate, $*$ coefficient conjugation, $\operatorname{Sc}$ scalar part, $\lVert\tilde\Xi\rVert^{2}$ the topological norm; $\tilde A_\Phi$ the potential in the material sector $\mathbb B_\Phi$, $\Gamma$ a real phase function, $\theta_{\mathrm{cph}}=2\pi e\Gamma$ the connection angle; $e$ the charge, $h$ the action quantum, $c$ the speed of light, $m$ the mass, $\nu_m=m$; $\digamma_{\mathrm{cph}}$ the unimodular central phase; $\tilde F$ the field strength, $\tilde J_{\Phi,\mathrm{sp}}=i\tilde\Xi\tilde\Xi^{*}$ the naive bilinear; $Q_x,Q_t$ the exponents of the test solution, $\xi$ its scalar factor; $Z$ the source normalisation; $\vec E_g,\vec B_g$ and $\xi_g,\vec A_g$ the boson's fields and potentials, $\vec E_{\tilde\nabla_{\mathrm{gco}},\Phi},\vec B_{\tilde\nabla_{\mathrm{gco}},\Phi}$ the matter's, $\tilde J_{\tilde\nabla_{\mathrm{gco}},\Phi},\rho_{\tilde\nabla_{\mathrm{gco}},\Phi}$ the matter's current and density, $\mu_0$ the permeability, $r_5,\dots,r_8$ the source's residual combinations.

## The Load-Bearing Ideas

### 1. The prescription, and what the conjugate entry is not

The prescription is $\tilde\Xi\mapsto\tilde\nabla_\Phi\tilde\Xi+2\pi ie\tilde A_\Phi\tilde\Xi$, giving the pair $\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ and $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$ with $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}=(\tilde\nabla_\Phi)^{\natural}+2\pi ie\tilde A_\Phi^{\natural}$ the quaternion conjugate of the operator; the term $2\pi ie\tilde A_\Phi\tilde\Xi$ is the interaction term and is exactly what the localization of the phase forces. Since $\natural$ fixes $e_t$ and negates $\vec e_{\imath}$, $\tilde A_\Phi^{\natural}=A_te_t-\sum_{\imath} A_{\imath}\vec e_{\imath}$, so for a purely electric potential $\tilde A_\Phi^{\natural}=+\tilde A_\Phi$ and the two members carry opposite entries, while for a purely magnetic one they carry the same — three cases easily misread as one coupling sharing a coefficient. The connection stays in $\mathbb B_\Phi$ because $(i\tilde A_\Phi)^{*}=-i\tilde A_\Phi^{*}=i\tilde A_\Phi$ there; the factor $i$ converts the anti-Hermitian connection into a Hermitian coupling. Each covariant component $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial/\partial R_{\imath}+2\pi ieA_{\imath}$ is a central scalar operator with $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$. The mirror construction — derivative and connection both on the right — is the same construction seen through $\natural$ and is equally covariant; what is not covariant is the mixed combination, a left gradient with the connection inserted on the right.

### 2. Covariance is exact, massive as well as massless

The pair holds in every representative when it holds in one, because the mass term is linear in the field and the local phase is one central scalar multiplying from the left, so both members acquire the same factor $\digamma_{\mathrm{cph}}$ and not $\bar\digamma_{\mathrm{cph}}$. The second-order consequence carries the curvature through the operator identity $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}=\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}+2\pi ie\tilde F$. Read as an entry of the array rather than a term in an equation, the whole coupling is a single element in the diagonal slot, $B_{RR}=2\pi ie\tilde A_\Phi$ — one addition, and it is this one.

### 3. The naive bilinear fails, and the failure is exact

| property of $i\tilde\Xi\tilde\Xi^{*}$ | status |
| --- | --- |
| invariant under a unimodular central phase | yes: $(\digamma\tilde\Xi)(\digamma\tilde\Xi)^{*}=\digamma\tilde\Xi\tilde\Xi^{*}\digamma^{*}=\lvert\digamma\rvert^{2}\tilde\Xi\tilde\Xi^{*}$ |
| anti-Hermitian, hence in the material sector | yes: $\tilde J_{\Phi,\mathrm{sp}}^{*}=-\tilde J_{\Phi,\mathrm{sp}}$, the sector of the four-current |
| scalar part of the $ic\rho$ form | yes: $\operatorname{Sc}(\tilde\Xi\tilde\Xi^{*})=\lVert\tilde\Xi\rVert^{2}\ge0$, so the scalar part is $i\lVert\tilde\Xi\rVert^{2}$ |
| conserved on solutions | no |

The divergence is $\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{sp}})=\frac{\partial}{\partial R_t}\operatorname{Sc}(\tilde J_{\Phi,\mathrm{sp}})+\operatorname{div}\vec J$, and one exact solution is enough to show it does not vanish: with $\xi=\exp(iQ_x-Q_t)$ and $\tilde\Xi_R=\frac12\xi(-e_t-i\vec e_x+\vec e_y+i\vec e_z)$, the gradient gives $\tilde\nabla_\Phi\tilde\Xi_R=\frac12(-e_t+i\vec e_x)\xi(-e_t-i\vec e_x+\vec e_y+i\vec e_z)=0$, the left factor annihilating the right one term by term. This field is a solution of the first member of the massless pair, its $L$ part is zero, and $\tilde J_{\Phi,\mathrm{sp}}=ie^{-2Q_t}(e_t+i\vec e_x)$ has scalar part $ie^{-2Q_t}$ of the required form — yet the divergence is $-2e^{-2Q_t}$, equal to $-2$ at the origin and non-zero everywhere. The algebra offers the field, its conjugate and two products for a bilinear of this kind, and the naive product is the one that fails.

### 4. The mixed invariant is fixed only on the solution set

The sourced Maxwell equation is $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, and the source term is the one element of the coupled system the algebra has not supplied; an external treatment — A. I. Arbab, *Coupling of a biquaternionic Dirac field to a bosonic field*, arXiv:1708.06230v2 — records the identity $\vec B_g\cdot\vec B_{\tilde\nabla_{\mathrm{gco}},\Phi}-\frac{1}{c^{2}}\vec E_g\cdot\vec E_{\tilde\nabla_{\mathrm{gco}},\Phi}=\mu_0(\vec A_g\cdot\vec J_{\tilde\nabla_{\mathrm{gco}},\Phi}-\xi_g\rho_{\tilde\nabla_{\mathrm{gco}},\Phi})$, with $\vec E_g=-\vec\nabla_\Phi\xi_g-\partial\vec A_g/\partial r_t^{\prime}$ and $\vec B_g=\vec\nabla_\Phi\times\vec A_g$. The left side is a mixed invariant, the cross-contraction $\frac12\sum_{\imath,\jmath}F_{g,\imath\jmath}F_{\tilde\nabla_{\mathrm{gco}},\imath\jmath}$ of the two field strengths, and the right side is the pairing of the boson potential with the matter source: once two fields are coupled the mixed invariant is not free but fixed by the source. Written as a residual with the source's own combinations, $\vec B_g\cdot\vec B_{\tilde\nabla_{\mathrm{gco}},\Phi}-\frac{1}{c^{2}}\vec E_g\cdot\vec E_{\tilde\nabla_{\mathrm{gco}},\Phi}-\mu_0(\vec A_g\cdot\vec J_{\tilde\nabla_{\mathrm{gco}},\Phi}-\xi_g\rho_{\tilde\nabla_{\mathrm{gco}},\Phi})=\frac{1}{2\pi ce}\vec\nabla_\Phi\cdot\vec r_6+\vec A_g\cdot\vec r_7-\frac{\xi_g}{c^{2}}r_5-\frac{1}{2\pi ce}\frac{\partial r_8}{\partial r_t^{\prime}}$, the identity holds exactly on the solution set of the four equations and not for arbitrary fields. In the two-field coincidence it reads $\epsilon_0\vec E^{2}-\vec B^{2}/\mu_0=\xi\rho-\vec A\cdot\vec J$. The domain is the source's own: its matter fields are built from its own biquaternion Dirac field in its own conventions, read off a Maxwell-like system that costs one of the field's four coefficients; and the same source carries three further claims — an inertial and a "magnetic" mass separately conserved, its own continuity equation — none of which is adopted here.

### 5. What is supplied, what is transcribed, what is interpretation

The algebra supplies a canonical abelian coupling, since the symmetry group is the $*$-unitary part of the centre and the centre is the only place a central phase can live; the covariant derivative as the localization of the phase, the interaction term not being added by hand; exact covariance massive as well as massless; the second-order equation with its curvature term; a material-sector connection, so the sector decomposition is respected; and one addition in one diagonal slot. It only transcribes the minimal-coupling principle itself — the standard global-to-local argument carried into the algebra — the value of the coupling, since $e$ is a parameter the algebra does not fix, and the standard results of the Dirac theory. What is interpretation: reading the coupled equation as a Dirac field propagating in a background connection is a geometric reading of an algebraic construction, the algebraic content being the transformation law, the covariance and the component form. The gap is left visible: no product of the field with its conjugate that the algebra offers is conserved, and which object the conserved interaction current is remains open.

## Situation in Case of a Chosen Axis

**This section is conditional.** One axis is chosen for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. Replacing the gradient by the covariant derivative gives the coupled pair, and the interaction term is forced by localizing the central phase rather than added by hand.
2. The conjugate entry is not the negative of the entry, so the electric and magnetic potentials act differently on the two members, and the $i$ factor makes the connection Hermitian.
3. The pair is exactly covariant massive as well as massless, because the linear mass term takes the same central factor as the derivative.
4. The bilinear $i\tilde\Xi\tilde\Xi^{*}$ is invariant, anti-Hermitian, in the material sector, and of the $ic\rho$ form, but it is not conserved: an exact solution gives divergence $-2e^{-2Q_t}$. A conserved Hermitian current of the pair exists (the two-part current of The Current Algebra) but it also fails on this solution.
5. An external identity fixes the mixed invariant by pairing the boson potential with the matter source only on the solution set, and the algebra supplies the coupling's home but not its current or its charge's value.

## One-Sentence Version

Left-multiplying Dirac's gradient by the covariant derivative produces a pair that is exactly covariant even with mass, while the natural bilinear source is invariant and in the right sector but not conserved — divergence $-2$ at the origin for an explicit solution — leaving the conserved current, and the mixed invariant's off-shell meaning, outside what the algebra supplies.

## What This Simplification Omits

- The field and phase-symmetry preliminaries, the which-equation subsection, the sign-convention and left-action discussions in full, the Pauli–gamma comparison, the open questions and the notation table.

Kept: the claim; the symbol list; the prescription with the conjugate-entry cases and the sector/Hermiticity remark; the covariance and single-slot statements; the naive-bilinear table with all three exact properties and the explicit counterexample with its divergence; the mixed-invariant identity with its residual form, domain and unadopted claims; and the supplied/transcribed/interpretation division.
