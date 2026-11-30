# __Redundancy and the Information in the Orbit in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/redundancy-and-the-information-in-the-orbit-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The orbit $\mathcal{O}(\tilde A_{\Phi})=\{\tilde A_{\Phi}-\tilde\nabla_{\Phi}\Gamma:\Gamma\ \text{a real scalar function}\}$ — the set of potentials related by a local phase function $\Gamma$ — is a redundancy and not a loss: it is the fibre of the curvature map, it carries no state information (every information measure, beginning with the relative entropy, is constant along it, and the abelian phase acts *literally trivially* on the informational sector), while what it does carry is structure — the symmetry group and, globally, the holonomy.

## The Load-Bearing Ideas

### 1. The orbit is a torsor: a copy of the group with no distinguished point

The orbit is the image of $\Gamma\mapsto\tilde A_{\Phi}-\tilde\nabla_{\Phi}\Gamma$ over the abelian group $\mathcal{G}$ of real scalar functions under pointwise addition. The map is affine and its linear part is injective modulo constants: if $\tilde\nabla_{\Phi}\Gamma=e_{t}\partial\Gamma/\partial R_{t}+\vec e_{x}\partial\Gamma/\partial R_{x}+\vec e_{y}\partial\Gamma/\partial R_{y}+\vec e_{z}\partial\Gamma/\partial R_{z}=0$ then every partial derivative vanishes and $\Gamma$ is constant, so the kernel is the one-dimensional space of constants and the group acting freely and transitively is $\mathcal{G}$ modulo them:

$$
\mathcal{O}(\tilde A_{\Phi})\cong\mathcal{G}/\mathbb{R}.
$$

A space on which a group acts freely and transitively is a torsor: a copy of the group with no identity point. There is no preferred member — no "the" connection — because singling one out would need a fixing condition, and the framework supplies none. The orbit is also convex, an affine subspace of the space of $\mathbb{B}$-valued one-forms translated by $\tilde A_{\Phi}$, with tangent space the pure gradients.

Mode by mode: a gradient acts as left multiplication by $iK$ with $K=\sum_{\imath\in\{t,x,y,z\}}2\pi\nu_{\Phi,\imath}e_{\imath}$, so a pure gradient with real amplitude $g$ spans the real line through $iK$ — rank one per mode, rank zero only for the constant mode $k=0$, on which there is no redundancy. Verified numerically: for generic wavevectors and amplitude the four component ratios of $iKg$ to those of $K$ agreed to $2\times10^{-16}$.

### 2. Two descriptions, not two configurations: the covariant derivative

With $D=\tilde\nabla_{\Phi}+i\kappa\tilde A_{\Phi}$, $\kappa=2\pi Q/h$, the connection and the matter field shift together,

$$
\tilde A_{\Phi,2}=\tilde A_{\Phi}-\tilde\nabla_{\Phi}\Gamma,\qquad
\tilde\Xi_{2}=\digamma_{\mathrm{cph}}\tilde\Xi,\qquad
\digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cph}}),
$$

with the connection angle $\theta_{\mathrm{cph}}:=Q\,2\pi\Gamma/h$ real because $Q$ and $\Gamma$ are, so the link is a phase of modulus one. The three shifts are arranged so that $D_{2}\tilde\Xi_{2}=(i\kappa\tilde A_{\Phi}+\tilde\nabla_{\Phi}-i\kappa\tilde\nabla_{\Phi}\Gamma)\digamma_{\mathrm{cph}}\tilde\Xi=\digamma_{\mathrm{cph}}D\tilde\Xi$: the derivative of the transformed field in the transformed background is the transform of the derivative, which is why the two members describe one configuration.

### 3. The orbit is the fibre of the curvature map, and the count $4\to3\to2$ follows

With the field strength $\tilde F=\mathrm{Vect}((\tilde\nabla_{\Phi})^{\natural}\tilde A_{\Phi})$, a local transformation gives $\tilde F_{2}=\mathrm{Vect}((\tilde\nabla_{\Phi})^{\natural}\tilde A_{\Phi})-\mathrm{Vect}(\Box_{\Phi}\Gamma e_{t})=\tilde F$ — invariant, because $(\tilde\nabla_{\Phi})^{\natural}\tilde\nabla_{\Phi}\Gamma=\Box_{\Phi}\Gamma e_{t}$ is pure scalar with no vector part. So the orbit is the fibre of $\tilde A_{\Phi}\mapsto\tilde F$, and only the pure-gradient scalar changes along it:

$$
S=\mathrm{Sc}\bigl((\tilde\nabla_{\Phi})^{\natural}\tilde A_{\Phi}\bigr)=\frac{\partial A_{0}}{\partial R_{t}}+\mathrm{div}\,\vec A,\qquad S_{2}=S-\Box_{\Phi}\Gamma,
$$

so the Lorenz condition $S=0$ is a choice of representative, not a physical statement. The curvature's invariance and $S$'s pure-gradient character are the two halves of one fact: the orbit is the fibre, the curvature the base, and the scalar part the coordinate along the fibre. Both were checked on a superposition of three plane-wave modes with generic wavevectors and amplitudes: the vector part unchanged to within $5\times10^{-16}$, the scalar part shifted by exactly $-\Box_{\Phi}\Gamma$ to within $9\times10^{-16}$, and the component identity $\tilde F=\tfrac12\sum_{\imath,\jmath}F_{\imath\jmath}\bar e_{\imath}e_{\jmath}$ with $F_{\imath\jmath}=\partial A_{\jmath}/\partial R_{\imath}-\partial A_{\imath}/\partial R_{\jmath}$ agreeing to $5\times10^{-16}$; a connection $-\tilde\nabla_{\Phi}\Gamma$ through zero came out with vanishing vector part to $2\times10^{-16}$ and scalar part $-\Box_{\Phi}\Gamma$ to $2\times10^{-16}$ (the sign being carried by the direction of the shift, fixed by $\tilde A_{\Phi,2}=\tilde A_{\Phi}-\tilde\nabla_{\Phi}\Gamma$).

Any connection can be removed at one point: with $\Gamma(\tilde Q)=\sum_{\imath}A_{\imath}(x_{\imath}-x_{0\imath})$ one has $\tilde\nabla_{\Phi}\Gamma=\tilde A_{\Phi}(\tilde Q_{0})$, so the transformed connection vanishes at $\tilde Q_{0}$. Hence no invariant local function of $\tilde A_{\Phi}$ exists — every such function would be constant along the orbit, which passes through zero there — and the first non-trivial invariant is the curvature, the obstruction to extending the elimination from a point to a neighbourhood.

The count follows from the rank of the gradient map: the connection has four real components per point (the material condition making $A_{0}=ia'_{t}$ imaginary and $A_{1},A_{2},A_{3}$ real); the one real phase function removes one direction per mode; off shell that leaves $4-1=3$; and the $j=0$ component of $\sum_{\imath}\varepsilon_{\imath}\partial F_{\imath\jmath}/\partial R_{\imath}=J_{\jmath}$ — the Gauss law, with no second time derivative — constrains initial data rather than evolving it, removing one more, leaving $4-1-1=2$, the two transverse polarizations. The standard $4\to3\to2$ counting is reproduced by the rank of the biquaternion orbit, and it is stated for *real* components: four unconstrained complex components would carry eight real ones and the arithmetic would not close on two. The point is that the count is a statement about the fibre — the orbit is exactly the one direction per mode that the count discards.

### 4. The orbit carries redundancy, not state

The orbit carries no state information: no observable distinguishes two members, because every observable is invariant and the members differ by a local transformation. The framework sharpens this — the two members define *unitarily equivalent* states, so not merely the values of observables but the entire information-theoretic relation is constant along the orbit. The orbit also carries structural information: a torsor is not nothing. Its existence says a connection is a representative rather than an object; its size is the group of phase functions; its non-triviality over a region is the curvature. So if "the information in the orbit" means state information, the answer is zero; if it means structural information, the answer is the symmetry group and the holonomy, entirely in the orbit's global shape.

The exact form uses relative entropy. With $\omega$ a state in background $\tilde A_{\Phi}$ and $\omega_{2}=\omega\circ\mathrm{Ad}_{k^{-1}}$ the corresponding state in $\tilde A_{\Phi,2}$, the local central phase $\digamma_{\mathrm{cph}}(\tilde Q)=\exp(i\theta_{\mathrm{cph}}\tilde Q)$ is central and of unit phase, so the automorphism is inner and implemented by a $*$-unitary and the GNS representations are unitarily equivalent. Hence

$$
S(\tilde\zeta_{\Psi,\tilde A_{\Phi,2}}\Vert\tilde\zeta_{\Psi,\tilde Q_{1,2}})=S(\tilde\zeta_{\Psi,\tilde A_{\Phi}}\Vert\tilde\zeta_{\Psi,\tilde Q_{1}}),
$$

the invariance of the Umegaki relative entropy under $*$-unitary conjugation of both arguments, $S(\tilde Q\rho\tilde Q^{\dagger}\Vert\tilde Q\sigma\tilde Q^{\dagger})=S(\rho\Vert\sigma)$. Checked on explicit superpositions: with Bloch vectors $\vec s_{\Psi}=(0.35,-0.55,0.28)$ and $\vec s=(0.6,0.1,-0.42)$ and a rotation by $0.9$ radians about the axis $(1,2,-0.5)$, the relative entropy took the value $0.626042709560$ before and after, agreeing to $3\times10^{-16}$.

Three consequences. No information measure can detect the orbit — relative entropy being the sharpest distinguishability measure. The invariance is not confined to relative entropy: every functional invariant under $*$-unitary conjugation inherits it (the spectrum of $\tilde\zeta_{\Psi}$, the fidelity, any $f$-divergence, and a subsystem's entanglement entropy for a phase acting as a local $*$-unitary), so the redundancy is a property of the representation rather than of a particular measure. And the abelian orbit is invisible to the informational sector: the symmetry group is the $*$-unitary part of the centre, so $\digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cen}})$ ($\theta_{\mathrm{cen}}$ the real argument of a unit complex number) commutes with every element of $\mathbb{B}$, and on a state $\tilde\zeta_{\Psi}\in\mathbb{B}_{\Psi}$

$$
\tilde\zeta_{\Psi}\longmapsto\digamma_{\mathrm{cph}}\tilde\zeta_{\Psi}\digamma_{\mathrm{cph}}^{\dagger}=\lvert\digamma_{\mathrm{cph}}\rvert^{2}\tilde\zeta_{\Psi}=\tilde\zeta_{\Psi}:
$$

the state is not merely unitarily equivalent to its transform, it is *literally unchanged*. The redundancy is the statement that the algebra carries no Hermitian observable conjugate to its central phase — the generator of the orbit is the central imaginary $i$, which commutes with everything, so no observable can read it. The redundancy is the price of the algebra having a centre, and the centre is what supplies the abelian symmetry group.

### 5. The global invariant is the holonomy

The orbit is locally trivial but not globally, and the global obstruction is the only place its structure becomes a physical number. Elimination on a neighbourhood is possible exactly when the curvature vanishes there (a flat connection is locally a gradient); globally a flat connection need not be a gradient, and its holonomy around a non-contractible loop is the obstruction:

$$
\tilde U(C)=\mathcal{P}\exp\Bigl(\frac{2\pi iQ}{h}\oint_{C}\sum_{\imath}\varepsilon_{\imath}A_{\imath}\,dx_{\imath}\Bigr),
$$

with twice its scalar part the Wilson loop $W(C)=2\,\mathrm{Sc}\,\tilde U(C)$. The exponent is a pure number, and the expression is invariant under the gradient shift because a loop integral of a total derivative vanishes. In the framework the integrated connection is a material-sector object $\tilde A_{\Phi}\in\mathbb{B}_{\Phi}$ and the group element it exponentiates into belongs to the informational realization of the symmetry group, so the Wilson loop is a two-sector bilinear.

So the ordering is clean: the connection is a point in the orbit with no invariant local value; the curvature is the local invariant, the obstruction to eliminating the connection on a neighbourhood; the holonomy is the global invariant, the obstruction to eliminating it on a loop. The orbit is locally a fibre and globally a fibre bundle whose monodromy is physical.

The Aharonov–Bohm phase is the clearest demonstration: let a loop enclose flux confined to a tube the loop does not touch, so $\tilde F$ vanishes at every point of the loop. A local reading of the field strength would conclude the loop encloses nothing, yet the holonomy is $\tilde U(C)=\exp(i\theta_{\mathrm{flx}})$ with the flux angle $\theta_{\mathrm{flx}}=\Xi$ real because the enclosed flux is real, Stokes' theorem equating the loop integral to the flux through a bounding surface. The curvature is a local density and is zero on the loop; the connection along the loop is not; the loop integral measures the second and not the first. So the redundancy is not an inefficiency of description — the orbit carries a genuinely non-local, invariant phase, and the loop is the smallest object on which its structure becomes measurable.

### 6. Redundancy, loss, relocation — three operations that must not be conflated

| Operation | Map | Fibre | Reversibility | Information |
|---|---|---|---|---|
| Redundancy | descriptions → configurations | the orbit | a representative exists locally; the global obstruction is the holonomy | neither created nor destroyed; all measures orbit-invariant |
| Confinement | configurations → asymptotic records | the singlet collapse | not reversible; no choice of representative recovers the label | partonic labels inaccessible to the asymptotic algebra |
| Higgs relocation | symmetric-phase data → broken-phase data | the orbit of the phase | reversible on the full degrees of freedom; the mass is the record | conserved in total; relocated into the longitudinal mode |

The middle row belongs to the confinement article and the bottom row to the Higgs article. What the table makes visible is that the three are not variants of one another: redundancy has an *informationally empty* fibre (choosing a representative recovers the configuration), loss has a fibre that is informationally non-empty (distinct partonic configurations give the same asymptotic record, and no choice recovers them), and relocation has an orbit as its fibre too but its action on that orbit leaves a record, the mass, conserving the count of local degrees of freedom. The sector split is what keeps the three distinct inside one algebra.

In the framework the symmetry group is not put in by hand: it is the $*$-unitary part of the centre, $\mathrm{U}(1)=\{\exp(i\theta_{\mathrm{cen}})\}$, one-dimensional precisely because it is the centre, so a central action on $\mathbb{B}_{\Phi}$ is a shift by the identity direction. The orbit is a material-sector structure — the connection lies in $\mathbb{B}_{\Phi}$ and the shift is the gradient of a real scalar, again in $\mathbb{B}_{\Phi}$ — and the informational sector is blind to it: in the operational reading the orbit is not an unmeasured variable but a non-variable, since no observable's outcome distribution differs across it. The one place the two sectors meet is the holonomy, the single object in which the orbit's global structure is paired with a scalar part.

## What the Article Does Not Claim

- It does not claim the orbit carries state information: state information is zero; only structure (the symmetry group, the holonomy) is carried.
- It does not supply a principle fixing the representative: the framework records that none exists.
- It does not treat the non-abelian orbit, whose transformation law is the adjoint one and whose reality condition is open.
- It does not claim an empirical consequence distinguishing the interpretation from standard connection theory: the orbit and its invariance belong to any formulation of an abelian connection theory, and the framework's contribution is to locate the symmetry group in the centre.
- It does not claim the Gauss-law step of the count: that is imported with the field equation, the framework supplying only the rank-one orbit.

## Five-Sentence Summary

1. The orbit of a connection under local phase shifts is a torsor, a copy of the group of scalar functions modulo constants with no preferred point.
2. It is the fibre of the curvature map, with only the pure-gradient scalar changing along it, which reproduces the $4\to3\to2$ count of a massless vector field in real components.
3. Every information measure is constant along it — the relative entropy's invariance under $*$-unitary conjugation — and acting on the informational sector the central phase changes nothing at all.
4. The orbit's only invariant content beyond the curvature is its global holonomy, measured by the Wilson loop and exhibited by the Aharonov–Bohm phase.
5. Redundancy, loss and relocation are three distinct operations sharing one algebra, distinguished by whether their fibre is informationally empty.

## One-Sentence Version

In biquaternion form the gauge orbit is a redundancy rather than a loss — the fibre of the curvature map, carrying no state information because the central phase is invisible to every Hermitian observable, and carrying structure only in its holonomy.

## What This Simplification Omits

- The introduction's inventory of the three operations and the companions, the detailed Fourier-space and covariant-derivative derivations, the open questions, the itemized ledger of supplied, transcribed and interpreted material, the summary, the summary of notation, and the further reading.

Kept: the orbit's definition, the torsor structure with the constant kernel, the rank-one result with $2\times10^{-16}$; the transformation law and the derivative identity; the fibre statement with the $5\times10^{-16}$ and $9\times10^{-16}$ checks, the point elimination and the absence of local invariants; the $4\to3\to2$ count with the reality-condition remark; the state/structural distinction; the relative-entropy invariance with the $0.626042709560$ and $3\times10^{-16}$ check and the three consequences; the trivial central action; the holonomy with the Wilson loop and the Aharonov–Bohm reading; the three-operation table; and the material/informational placement.
