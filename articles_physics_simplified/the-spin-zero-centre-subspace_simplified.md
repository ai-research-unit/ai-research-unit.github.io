# __Introduction to the Spin-Zero Centre Subspace (simplified)__

----> <a href="../articles_physics/the-spin-zero-centre-subspace.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The carrier of spin zero is the real line $\mathbb{R}e_t$ (the real multiples of the identity, real dimension one), its closure is the centre $\mathbb{C}e_t$ (real dimension two), the adjoint action of every invertible element fixes the line pointwise so the generator is the zero operator, and the two predicates disagree maximally on this carrier: the norm $N(Q_te_t)=Q_t^{2}$ separates its points while the vector square vanishes identically, so a scalar has a mass and no polarisation.

**The potency names.** The carrier meets two classes: the **scaled unipotents**, on the punctured scalar line, and the **nilpotents**, at the origin.

## The Load-Bearing Ideas

### 1. The carrier, the closure, and why the carrier is the line and not the centre

$$
\mathbb{R}e_t=\{te_t:t\in\mathbb{R}\},\qquad \mathbb{C}e_t=\mathbb{R}e_t\oplus\mathbb{R}(ie_t).
$$

The line is not built and not chosen: the identity is the one element the algebra supplies without a choice, and the line is the smallest nonzero subspace containing it. Under the trivial action every subspace is invariant, so irreducibility forces real dimension one; the centre has real dimension two and is therefore reducible, being the direct sum of two invariant real lines. Calling the centre the carrier names the closure, and the slip costs something: the two objects have different dimensions, different norms and different sector placements.

The centre is not a corner: a corner $\tilde\Pi_{\mathrm{id},\epsilon}\mathbb{B}\tilde\Pi_{\mathrm{id},\delta}$ has real dimension $2$ but its elements' products are not central, while every product of central elements is central; the two constructions cut the algebra differently and coincide in no case. The multiplicity two belongs to the space, not to the carrier: $\mathbb{R}e_t$ and $\mathbb{R}(ie_t)$ are each fixed pointwise and are the real and imaginary parts of one complex line — the price of reading a real space complexly, and the first appearance of a factor of two that returns in the double eigenvalue and in the two real modes of the vacuum.

### 2. Every invertible fixes it, and the character theorem

$$
u\,(te_t)\,u^{*}=t\,uu^{*}=te_t,
$$

because the identity is central and $uu^{*}=e_t$; verified on two hundred random units with largest deviation $4.6\times10^{-16}$. The converse: if $uXu^{*}=X$ for every invertible $u$ then $uX=Xu$ for every invertible element, hence for everything the invertibles generate, which is the algebra over $\mathbb{C}$, so $X$ is a complex multiple of $e_t$ — verified at the level of generators, the sum of the three norms $\lvert[\vec e_{\imath},X]\rvert$ being $0$ for central $X$ and at least $3.25$ for every non-central element tried. So the fixed space of the conjugation is exactly the centre.

The character theorem, and why the norm is needed: invariance alone does not force a complex line to be the centre. For a line $W$ with $uWu^{*}\subseteq W$, one has $uwu^{*}=\chi(u)w$ for a character $\chi$; multiplicativity of the norm gives $\chi(u)^{2}=1$, so $\chi$ takes values in $\{\pm1\}$, and the group of invertibles being connected, a continuous such character is constant, and $\chi(e_t)=1$ gives $\chi=1$. Without the invariance of the norm a line could be scaled by an arbitrary nonzero complex number. The theorem costs two hypotheses (a multiplicative norm, a connected group) and buys uniqueness: "the" centre is a legitimate name, which the other two carriers do not have, their axes being free parameters.

### 3. The action is trivial, and that is the content

Writing a rotor as $\tilde u=\exp(\theta A(\vec u))$ with $A(\vec u)=\tfrac12\vec u$, the commutator $[\tfrac12\vec u,te_t]$ vanishes identically, so the generator acts as the zero operator, the only weight is $0$, the spin is $0$, $2s+1=\dim_{\mathbb{R}}$ reads $1=1$, and a full turn has operator $+1=(-1)^{2s}$. A carrier whose action is trivial is the smallest representation of any group, and it exists here for one reason: the identity element of an algebra is always central. The triviality is a statement about one action, not about the subspace: the centre is fixed by the adjoint action and not by left multiplication, since $\tilde u e_t=\tilde u$ is a unit quaternion and not central unless $\tilde u=\pm e_t$, and the left multiples of $e_t$ span six of the eight real dimensions.

### 4. The two numbers: the norm separates, the spectrum does not

| Quantity on the centre | Value | What it does |
|---|---|---|
| algebraic norm | $N(Q_te_t)=Q_t^{2}$, zero only at the origin | separates the points; every nonzero central element is invertible, inverse $Q_t^{-1}e_t$; no zero divisor |
| second predicate | $B^{2}(Q_te_t)=0$ identically, $\eta_{\pm}=Q_t$ | separates nothing; the whole centre is Non-Radial |

The norm's zero locus is the origin alone, so the centre is a copy of the complex field inside the algebra, the only carrier of the three on which the norm is a genuine function of the value. The real part is indefinite: with $Q_t=a+ib$, $N=(a^{2}-b^{2})+2iab$, of inertia $(1,1)$, positive on $\mathbb{R}e_t$, negative on $\mathbb{R}(ie_t)$, vanishing on $a=\pm b$ — and on those lines the norm itself is not zero but $\pm 2i$, verified exactly. A reader reporting from the real part that the centre is isotropic has reported a fact about one real form; the complex norm has no isotropic line in the centre.

With $B^{2}=0$ identically, the spectrum is $\{Q_t\}$ and the element satisfies the degree-one relation $X-Q_te_t=0$: one number, one eigenvalue. Degenerate and not defective — a central element mixes no two directions because it moves nothing at all, and the multiplicity two is again the two-dimensional real space over the one-dimensional complex one. So a nonzero central element is Regular and Non-Radial and lies in the scaled unipotent stratum $\Sigma_{10}$; the origin lies in the nilpotent stratum $\Sigma_{00}$, the one point all three carriers share; the centre meets neither the scaled idempotent stratum $\Sigma_{01}$ nor the apotent stratum $\Sigma_{11}$, structurally, because the vector part vanishes on it and the vector part is what the second predicate and the mass-in-motion sector require.

The reading: the predicates disagree maximally here and nowhere else so sharply — a scalar has a mass, its norm being a nonzero function of the value, and no internal spectrum, its value not splitting into components; that is the algebraic form of "a scalar has a mass and no polarisation." The norm is not injective: $N(-Q_t)=N(Q_t)$ (verified to $0$), so the map $Q_t\mapsto Q_t^{2}$ is two-to-one away from the origin and branched there, and the sign it cannot see is the one the adjoint action cannot see either, $\{\pm e_t\}$ being its kernel. The modulus is a different form: the Hermitian square is $(\xi e_t)(\xi e_t)^{*}=\lvert\xi\rvert^{2}e_t$, real and non-negative, the object a normalisation or probability density uses; $N$ is the algebra's quadratic form, multiplicative and complex, $\lvert\xi\rvert^{2}$ the Hilbert form, real — the entry uses the first for the algebra and the second for the physics and does not identify them.

### 5. The phase, and the charge

$$
Q_t=re^{i\vartheta}\ \Longrightarrow\ N(\xi e_t)=r^{2}e^{2i\vartheta},
$$

verified to $9\times10^{-16}$ on one hundred random values: the modulus of the norm is the square of the amplitude and the argument of the norm is twice the phase of the field — a second occurrence of the halved angle, with no rotation in sight. A quadratic quantity loses a sign, so the phase is recovered only up to $\pi$: the phase is a coordinate on a circle of circumference $2\pi$ read through a map of degree two, and a value and its negative are the two preimages of one norm. The closure adds exactly one degree of freedom and it is the phase: the carrier is an amplitude together with a sign, and the perpendicular line $\mathbb{R}(ie_t)$ supplies the angle.

The continuous phase: a central phase $\exp(i\vartheta)e_t$ multiplies a central value by a scalar and stays central for every $\vartheta$, verified for seven angles across the range; the same test on the material sector succeeds only at the two ends, the anti-Hermitian defect for a random anti-Hermitian element being $0$ at $\vartheta=0$ and $\vartheta=\pi$ and between $1.9$ and $6.4$ at the interior angles. The centre carries a continuous phase; the material sector carries a sign; the spin-half carrier admits the circle only through the idempotent of its axis, which is why its charge is a different object. A charge is a phase, and a phase that acts on a value is a one-parameter group of multiplications.

The sector question has no invariant content: $\mathbb{B}_C\cap\mathbb{B}_\Psi=\mathbb{R}e_t$ and $\mathbb{B}_C\cap\mathbb{B}_\Phi=\mathbb{R}(ie_t)$, and since $\mathbb{B}_\Phi=i\mathbb{B}_\Psi$ with $i$ central and invertible, to declare a scalar material is to declare that its value is imaginary — a choice of phase, not a statement about the field. Conjugation sends $\xi=re^{i\vartheta}$ to $re^{-i\vartheta}$: on the centre this is the whole of charge conjugation, a reflection of the phase coordinate with the amplitude untouched, so a real scalar is a fixed point and its own antiparticle while an imaginary one is not. The conserved current $\tilde J_\Phi=\tfrac i2(\xi^{*}\tilde\nabla_\Phi\xi-\xi\tilde\nabla_\Phi\xi^{*})$ vanishes identically for real $\xi$ — Noether's theorem applied to the central phase, read at the level of the field.

### 6. What spin zero forbids, and the group it sits in

No internal vector: the value space is the rotationally invariant subspace, so a field valued there has no internal direction to act on and no internal vector to precess — everything an internal vector produces is absent by construction, not by suppression. No scalar ray in the module: the simple module is $\mathbb{C}^{2}$, the Lorentz group acts on it by the irreducible spin-$\tfrac12$ representation, and the only vector fixed by all of it is $0$ (the orbit of a random nonzero vector spans the plane on one hundred draws); the algebra has no one-dimensional module either, since a nonzero element has rank two and generates the whole algebra as a left ideal and every module is a sum of copies of $\mathbb{C}^{2}$. A scalar is a value of this carrier and not a ray of the module, appearing only as a singlet inside a tensor power — the antisymmetric vector of $\mathbb{C}^{2}\otimes\mathbb{C}^{2}$, verified to $3.2\times10^{-16}$. No intrinsic magnetic moment (which needs an intrinsic spin or an internal current distribution — a single complex scalar has neither), and no magnetic field: one complex coefficient gives no field-strength tensor and no electric–magnetic split, so the absence is not a limit or an approximation, the theory having no object out of which a magnetic field could be built. The force is central because the value is rotationally invariant; the qualification is that orbital magnetic effects of a moving charge are present for any charged particle and are not intrinsic magnetism.

The group is the centre times the sphere: $\mathrm{U}(2)\cong(SU(2)\times\mathrm{U}(1))/\mathbb{Z}_2$, the abelian factor being exactly the central phase, the $SU(2)$ factor the real quaternion sphere and the $\mathbb{Z}_2=\{\pm e_t\}$ the kernel of the adjoint action. Centrality is globality: the phase multiplies every element and every subspace by the same scalar, so it acts identically everywhere, and there is no point at which a comparison could detect a variation — the framework's continuous symmetry is global by structure, not by assumption. The central phase cannot vary from event to event: it would need a compensating object, and the generator $ie_t$ is central, so any such object would commute with everything and compensate nothing. The ceiling: a larger group needs generators outside the centre and outside the real triple, the anti-Hermitian sector of real dimension four gives $\mathfrak{u}(2)$ exactly, and the route past it is an enlarged carrier $M_n(\mathbb{B})\cong M_{2n}(\mathbb{C})$ with group $\mathrm{U}(2n)$.

## What the Article Does Not Claim

- No dynamics: no action, no potential, no propagation; and no mass value — the norm is a quadratic form and the mass is a parameter of an equation, not a function of the value.
- The label $s=0$ is the highest weight of the rotation generator; the Lorentz label of a scalar is $(0,0)$ and the entry does not derive the Lorentz classification.
- No quantisation: the Born rule, Fock space and the statistics of the scalar are outside; the entry states the carrier and the form and stops.
- The triviality is one action's: the centre is fixed by the conjugation and not by left multiplication, so a statement about the trivial action is not a statement about the algebra's action as a whole.
- The sector declaration is a convention: material and informational are two real lines of one centre, exchanged by the central $i$.
- The ceiling stands: the central phase is uniform inside $\mathbb{B}$, and the broken phase of the vacuum needs a carrier the algebra does not have.
- No non-abelian content: the scalar sector carries one abelian phase and no internal symmetry of its own.
- The multiplicity two is a multiplicity of the space and not two carriers, and the two preimages of one norm are one field up to a sign.
- The norm $Q_t^{2}$ and the modulus $\lvert Q_t\rvert^{2}$ are different objects and both are needed; the first is the algebra's quadratic form, the second the form a probability needs.

## Five-Sentence Summary

1. The spin-zero carrier is the real line $\mathbb{R}e_t$, of real dimension one, whose closure is the centre $\mathbb{C}e_t$, of real dimension two, and irreducibility under the trivial action forces the carrier to be the line rather than the centre.
2. Every invertible element fixes the line pointwise, the converse identifies the fixed space with the centre, and the character theorem that makes the carrier unique needs the multiplicativity of the norm and the connectedness of the group.
3. The generator is the zero operator, so the spectrum is $\{0\}$ with multiplicity one on the line and two on the closure, the spin is $0$, $2s+1=1$, and a full turn gives $+1$.
4. The norm $Q_t^{2}$ separates the points of the centre and makes every nonzero central element invertible, while the vector square vanishes identically and makes the whole centre Non-Radial — so a scalar has a mass and no polarisation.
5. The closure adds the phase, with $\arg N=2\vartheta$ and a continuous central phase that no other carrier admits, so the scalar's charge is a phase, and spin zero forbids an internal vector, a magnetic moment, a magnetic field and any scalar ray in the module.

## One-Sentence Version

The spin-zero carrier is the real identity line whose closure is the centre, where the norm separates every value while the spectrum separates nothing, and whose second real direction is the continuous phase that no other carrier carries.

## What This Simplification Omits

- The central-operator and central-square sections, the vacuum subsection's algebra, the interpretations, the Summary of Notation and Further Reading.

Kept: the carrier and closure with all three descriptions; the irreducibility argument; the Peirce-corner distinction; the multiplicity reading; the fixed-point proposition with the $4.6\times10^{-16}$ check and the converse with the $3.25$ bound; the character theorem with both hypotheses and what it buys; the trivial action with the generator, $2s+1=1$, the full turn and the left-multiplication asymmetry with the six dimensions; the norm and the second predicate with the zero locus, the inverse, the $(1,1)$ inertia, the $\pm2i$ lines, the degree-one relation, degenerate-not-defective, the $\Sigma_{10}$/$\Sigma_{00}$ placement and the reading; the double cover with the verification to $0$ and the Hilbert-form distinction; the polar form with the $9\times10^{-16}$ check, the halved angle, the added degree of freedom, the continuous phase with the $1.9$–$6.4$ defect range and the charge reading; the sector intersections, the non-invariance of the declaration, the conjugation reflection and the current; the four prohibitions with the $\mathbb{C}^{2}$ module, the hundred-draw fixed-space check and the $3.2\times10^{-16}$ singlet; the $U(2)$ decomposition, centrality-as-globality, the no-varying-phase argument and the ceiling with $M_n(\mathbb{B})$.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the centre's own fixed line, and the projection read is the spin-zero condition.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
