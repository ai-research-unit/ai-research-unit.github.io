# __Four-Vectors and the Interval (simplified)__

----> <a href="../articles_physics/four-vectors-and-the-interval.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The material sector $\mathbb{B}_\Phi$ — the anti-Hermitian half of the algebra, four real dimensions — is the only part of the algebra in which the order of events is written: the interval is its quaternionic norm, $-r_t'^{2}+r_x^{2}+r_y^{2}+r_z^{2}$, whose one negative sign is nothing but the square of the central imaginary placed on the time coordinate, and the sector is a Lie algebra rather than an algebra, with the Lorentz action coming from outside it. The group is a norm condition on the whole algebra and acts on both sectors; this entry treats its material four-vector content.

## The Load-Bearing Ideas

### 1. The sector and its two blocks

The material reversal is the composite $\tilde Q^{\flat}=-{}^{*}\tilde Q$, and the sector is its fixed space:

$$
\mathbb{B}_\Phi=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\},\qquad \tilde R_\Phi=ir'_te_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z,\qquad r'_t,r_x,r_y,r_z\in\mathbb{R}.
$$

In coordinates, with $\tilde Q^{*}=(\bar Q_t,-\bar Q_x,-\bar Q_y,-\bar Q_z)$, the fixed space of $-{}^{*}$ is the set of vectors with $Q_t$ purely imaginary and $Q_x,Q_y,Q_z$ real — the four real parameters above; the definition costs nothing and adds nothing, and the sector is a subspace of the algebra before any physical word is used. The prime on the temporal coordinate marks the convention that the temporal component carries the imaginary unit explicitly.

The temporal block $\mathbb{R}(ie_t)$ is a line and the spatial block $k=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$ is a three-space, and every claim about the sector either holds for both or distinguishes them. The other Hermitian half is $\mathbb{B}_\Psi$, the fixed space of ${}^{*}$ with basis $\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$; the two halves intersect in $\{0\}$, span the algebra, and the central imaginary exchanges them.

### 2. The interval is the norm, and its sign is $i^{2}$

On the sector the quaternionic norm is real — the general norm $\tilde Q\tilde Q^{\natural}$ is complex and real exactly on the two Hermitian halves — and

$$
N(\tilde R_\Phi)=\tilde R_\Phi\tilde R_\Phi^{\natural}=-r_t'^{2}+r_x^{2}+r_y^{2}+r_z^{2},
$$

a real quadratic form with one negative direction, the temporal one, and three positive. The temporal coordinate enters as $ir'_t$ and $(ir'_t)^{2}=-r_t'^{2}$; with a real temporal coefficient the form would be $r_t'^{2}+\lvert\vec r\rvert^{2}$, positive definite, with no N-null set and no cone — so the Lorentzian sign pattern is a consequence of the placement of $i$, which is itself a consequence of the involution that defines the sector. Nothing is added. The off-diagonal sign is a convention named once: here a timelike element has negative interval and a spacelike one positive, and the opposite convention is the informational sector or the exchange $\tilde Q\leftrightarrow i\tilde Q$, with the same geometry.

All four forms are real on the sector, because the star is minus the identity there, and their counts are $(3,1)$ for the quaternionic norm, $(4,0)$ for the Hermitian $H=r_t'^{2}+\lvert\vec r\rvert^{2}$, $(0,4)$ for the plain $P$, and $(1,3)$ for the K form; only two are indefinite and they are negatives of each other,

$$
N=-\mathrm{Kr},\qquad H=-P .
$$

The first identity is the whole of the coincidence of the two null sets: a material element is null for one exactly when it is null for the other, so a lightlike four-vector *is* a zero divisor. The inverse is $\tilde R_\Phi^{-1}=\tilde R_\Phi^{\natural}/N(\tilde R_\Phi)$, defined off the cone; the origin is the one null point that is not a zero divisor — null and annihilating nothing that is not already zero — which is why the cone without its apex is a smooth three-manifold and the apex is the singularity that closes it.

The interval is multiplicative, $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$, because the norm is the determinant of the $2\times2$ image, and the K, Hermitian and plain forms are not; so the sign of the interval of a product is the product of the signs of the factors — the product of two timelike elements is spacelike, a timelike and a spacelike give timelike, and a null factor makes the product null. That is the algebraic version of a composition law for causal character, which is what a worldline is. The proper time is $d\tau=\sqrt{-N(d\tilde R_\Phi)}=\sqrt{dr_t'^{2}-(dr_x^{2}+dr_y^{2}+dr_z^{2})}$, defined exactly off the N-null set, and it is the only place where the temporal unit enters the sector — as the constant converting spatial coordinates into the invertibles of the temporal one. The constant does not appear in the algebra: it appears in the identification of the temporal coordinate with a length, and in a medium $c=1/\sqrt{\epsilon\mu}$ varies, so the cone varies from point to point.

### 3. The sector is a Lie algebra, not an algebra

The star is an anti-automorphism, so $(\tilde R_{\Phi,1}\tilde R_{\Phi,2})^{*}=\tilde R_{\Phi,2}\tilde R_{\Phi,1}$: the product of two material elements is Hermitian exactly when they commute, and the square of a material element is always informational. A four-vector multiplied by a four-vector is a state or a density, not another four-vector. The bracket does not fail, because the commutator of two anti-Hermitian elements is anti-Hermitian:

$$
\tilde R_{\Phi,1}\tilde R_{\Phi,2}=-\bigl(r'_{1t}r'_{2t}+\vec r_1\cdot\vec r_2\bigr)e_t+i\bigl(r'_{1t}\vec r_2+r'_{2t}\vec r_1\bigr)+\vec r_1\times\vec r_2,
$$

$$
[\tilde R_{\Phi,1},\tilde R_{\Phi,2}]=2\,\vec r_1\times\vec r_2,
$$

the temporal coordinates cancelling exactly — verified numerically as well as symbolically. The temporal coordinate is therefore central and invisible to the bracket: two four-vectors with the same space part and different energies have the same bracket with everything, so the sector's bracket is $\mathfrak{su}(2)$ on a line, i.e. $\mathfrak{u}(2)=\mathbb{R}(ie_t)\oplus\mathfrak{su}(2)$, and not $\mathfrak{so}(1,3)$.

The two halves of the product are the two halves of the algebra: the commutator stays in the sector and is the compact part generating rotations; the anticommutator leaves it, is Hermitian, and is the non-compact part carrying the boosts — the Cartan decomposition obtained without naming the group. Since $i\vec e_x$ is Hermitian and $\vec e_x$ is material,

$$
\mathfrak{so}(1,3)=\mathfrak{su}(2)_J\oplus i\,\mathfrak{su}(2)_K,\qquad J\in\mathbb{B}_\Phi,\quad K\in\mathbb{B}_\Psi,
$$

and nothing in the sector alone generates a boost.

### 4. The Lorentz action comes from outside the sector

For $\tilde U\in\mathbb{B}$ with $N(\tilde U)=1$ the map $\Lambda_{\tilde U}(\tilde Q)=\tilde U\tilde Q\tilde U^{*}$ is real-linear, preserves the interval, and composes as an action — the sector preserved because the star is an anti-automorphism, the interval because the norm is multiplicative with $N(\tilde U)=N(\tilde U^{*})=1$, the action law by associativity. But the sector is preserved by every invertible $\tilde U$, unit or not; what the unit condition buys is the interval, since $N(\Lambda_{\tilde U}(\tilde Q))=\lvert N(\tilde U)\rvert^{2}N(\tilde Q)$ — so the congruences form a group larger than the Lorentz group, and a central rescaling $\tilde U=Q_te_t$ multiplies the sector by $Q_t^{2}$ and moves the interval by $\lvert Q_t\rvert^{4}$ while the unit invertibles act by isometries.

The unit group is the double cover: $\mathbb{B}^{\times}_{1}/\{\pm e_t\}\cong SO_{+}(1,3)$ and $\mathbb{B}^{\times}_{1}\cong\mathrm{Spin}(1,3)$, the map two-to-one, the kernel being the centre $\{\pm e_t\}$ — the statement that a rotor and its negative are the same frame. Every unit factors as a boost and a rotation,

$$
\tilde U=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r},\qquad \tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b},\qquad \tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r},
$$

with the boost factor on the left because the two do not commute in general; the boost factor is Hermitian and informational, the rotation factor real and in the quaternion layer. Rotations are inside the sector — $\tilde u_{\mathrm r}$ is a material element of unit norm and its congruence rotates the spatial block and fixes the temporal coordinate — and boosts are not: a sector closed under its own invertibles would generate only rotations.

The action is transitive on each class and preserves the class: timelike to timelike of the same interval, null to null of the same temporal sign, spacelike to spacelike of the same interval, the norm the only invariant. The two sheets of the timelike region are *not* exchanged, because the action preserves the sign of the temporal component — the proper orthochronous condition, a property of the connected component, since a single reflection would exchange them and a reflection is not in it. A frame is an orbit point, a change of frame is a rotor, the invariants are the quantities constant on the orbit.

Infinitesimally, $\tilde U=e_t+\epsilon\tilde A$ with $N(\tilde U)=1$ gives $Q_t(\tilde A)=0$ and $\Lambda_{\tilde U}(\tilde Q)=\tilde Q+\epsilon(\tilde A\tilde Q+\tilde Q\tilde A^{*})+O(\epsilon^{2})$: a bracket for an anti-Hermitian generator (the infinitesimal rotation) and an anticommutator for a Hermitian one (the infinitesimal boost), both corrections anti-Hermitian, the two cases being the two summands of the Cartan decomposition.

### 5. The spectrum is a Doppler pair, and the projectors are not material

For $\tilde P_\Phi=iEe_t+\vec p$ with $B=\lvert\vec p\rvert$ the characteristic equation is $\eta^{2}-2Q_t\eta+N=0$ with $Q_t=iE$ and $N=-E^{2}+B^{2}$, so

$$
\eta_{\pm}=i\left(E\pm B\right),\qquad \eta_{+}+\eta_{-}=2iE,\qquad \eta_{+}\eta_{-}=-m^{2},
$$

the two light-cone frequencies; for a massive momentum they are $f_{\mathrm{dop},\pm}=me^{\pm\theta_{\mathrm{rap}}}$ and their product is the mass squared. The eigenprojectors are Hermitian idempotents, $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t- i\vec u_p),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t+ i\vec u_p)$, so they lie in $\mathbb{B}_\Psi$ although $\tilde P_\Phi\in\mathbb{B}_\Phi$: the modes of a four-vector are states, and the sector that carries the vector does not carry its own decomposition. The branch is data: the pair of frequencies is fixed once the momentum is given, but saying both are non-negative needs $E\geq\lvert\vec p\rvert$, the choice of the future sheet, and the two sheets are not exchanged by the proper orthochronous group — so the branch is a Lorentz-invariant declaration and not a representative.

### 6. Seven four-vectors, one object in seven costumes

| four-vector | element | components | norm $N$ | reading of the norm |
| --- | --- | --- | --- | --- |
| four-position | $\tilde R=ir'_te_t+\vec r$ | $(r'_t,r_x,r_y,r_z)$ | $-r_t'^{2}+\lvert\vec r\rvert^{2}$ | the squared interval |
| four-velocity | $\tilde V_\Phi=i\gamma e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | $(\gamma,\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})$ | $-1$ | the normalisation |
| four-momentum | $\tilde P_\Phi=iEe_t+\vec p$ | $(E,\vec p)$ | $-m^{2}$ | the mass shell |
| four-wavevector | $\tilde\Upsilon_\Phi=i\omega e_t+2\pi\vec\nu_\Phi$ | $(\omega,\vec\nu_\Phi)$ | $0$ for light | the dispersion relation |
| four-potential | $\tilde A_\Phi=ia'_te_t+\vec A$ | $(a'_t,\vec A)$ | representative-dependent | not an invariant |
| four-current | $\tilde J_\Phi=i\rho e_t+\vec j$ | $(\rho,\vec j)$ | not fixed | not an invariant |
| four-force | $\tilde{\mathcal F}_\Phi=i\gamma\vec f\cdot\vec v\,e_t+\gamma\vec f$ | $(\gamma\vec f\cdot\vec v,\gamma\vec f)$ | not fixed | orthogonality to $\tilde V_\Phi$ |

Three have a fixed norm and four do not, and the difference is the physical content: position, velocity and momentum are level sets the motion cannot leave; the wavevector's norm vanishes exactly for light, a constraint rather than a level set; the potential, current and force have configuration-dependent norms, and for those the sector supplies the carrier and not the invariant. The four-velocity is a point of the timelike hyperboloid of radius $1$, the three-velocity a coordinate on it; the four-force is orthogonal to the four-velocity, and that orthogonality is the statement that such a force preserves the rest mass — a force whose temporal component is anything else changes $N(\tilde V_\Phi)$, i.e. the rest mass; the four-potential is a direction without a length, fixed only by a choice of representative; the four-current's norm is not fixed because a current is a density, and the continuity equation constrains the pair and not the norm.

### 7. What the sector cannot do

It is tempting to say that the four-vector is an element of the algebra and therefore that the algebra contains spacetime. It does not: the sector contains the points of a flat kinematic space and the invariants of its linear motions — no metric field, no connection, no equation of motion. No dynamics: the interval is constant on the sector and says nothing about how a four-vector changes, and laws that keep a worldline inside the cone, that cross it, and that do neither are all compatible with it. No field equation: the sector carries the four-potential and the four-current but no operator annihilating them into one. No statistics: the spectral pair is a pair of complex numbers, not occupation numbers, and no Fock space or spin–statistics connection is built. No curved metric: the form is constant on the sector, and a metric field would be a map from a base into it, and there is no base. No particle content and no absolute scale: the dictionary says what an element would be if it were a four-momentum, not that one is, and the norm is homogeneous of degree two, so the choice of a level set on which to normalise is a separate act.

The strongest objection is that this is the standard four-vector formalism with new letters, and a dictionary is not a derivation. Three statements here are theorems and not translations: the coincidence of the light cone with the zero-divisor cone, the split of the Lorentz algebra into one part inside the sector and one part outside it, and the presence of the eigenprojectors in the other sector. The second objection — that the $i$ on the time coordinate is put in by hand — fails because the sector is defined as the fixed space of the reversal, and on that fixed space the coefficient of $e_t$ is imaginary by definition: the signs are distributed by the involution, not chosen per element, and what is not available is a real four-plane whose norm is real and positive definite *and* indefinite somewhere else.

## What the Article Does Not Claim

- The algebra does not contain spacetime: the sector has no metric field, connection or equation of motion.
- No dynamics, field equation, statistics, curved metric, particle content or absolute scale is supplied.
- The readings are readings: every physical name attaches to an object defined without it.
- The indefinite forms are not two geometries: on this stratum $N=-\mathrm{Kr}$ and $H=-P$, and each statement names its chart.

## Five-Sentence Summary

1. The material sector is the fixed space of the reversal $-{}^{*}$, four real dimensions with an imaginary time coefficient and three real space coefficients.
2. Its quaternionic norm is real, $-r_t'^{2}+\lvert\vec r\rvert^{2}$, and the single minus sign is $i^{2}$, so the Lorentzian pattern is the placement of the imaginary unit rather than an addition.
3. The sector is a Lie algebra with bracket twice the cross product of the space parts and no temporal part, hence $\mathfrak{u}(2)$, while the Lorentz algebra splits into a material rotation summand and an informational boost summand.
4. The Lorentz action is a congruence from outside the sector, transitive on each norm class and preserving the sign of the temporal component, with a Doppler-pair spectrum whose projectors live in the other sector.
5. Seven four-vectors are one object in seven costumes, three of them with fixed norms, and the sector supplies neither dynamics, field equation, statistics, curved metric, particle content nor scale.

## One-Sentence Version

The material sector is a four-dimensional Lie algebra whose norm is the Minkowski interval — its sign being $i^{2}$ on the time coordinate — and whose Lorentz action, boost generators and spectral projectors all live outside it in the informational half.

## What This Simplification Omits

- The source table of mathematical articles, the twelve interpretation labels I.12.a–I.12.l beyond the ones folded into the text, the full orbit and exponential detail, and the Summary of Notation and Further Reading.

Kept: the four-vector display and the $-{}^{*}$ fixed-space definition with the coordinate reading; the temporal and spatial blocks; the $\mathbb{B}_\Psi$ complement and the central-imaginary exchange; the norm's reality on the halves with $N=-r_t'^{2}+\lvert\vec r\rvert^{2}$; the $i^{2}$ argument and the positive-definite counterfactual; the timelike-negative convention with its alternatives; all four forms with counts $(3,1)$, $(4,0)$, $(0,4)$, $(1,3)$ and the two identities; the null-set coincidence and the apex exception; the inverse formula; the multiplicativity with the causal composition and all three cases; the proper-time formula with $d\tau$ and the local-$c$ remark with $c=1/\sqrt{\epsilon\mu}$; the anti-automorphism, the product formula, the bracket $2\vec r_1\times\vec r_2$ and the central time; $\mathfrak{u}(2)$ and $\mathfrak{so}(1,3)=\mathfrak{su}(2)_J\oplus i\mathfrak{su}(2)_K$; the commutator/anticommutator and compact/non-compact reading; the congruence's three properties, the $\lvert N(\tilde U)\rvert^{2}$ scaling and the $Q_te_t$ rescaling; both double-cover isomorphisms and the kernel; the boost–rotation factorisation with both half-angle forms; rotations inside and boosts outside; transitivity, the norm as sole invariant and the unexchanged sheets; the infinitesimal expansion; the spectrum with $\eta_\pm$, both sums and products and the Doppler pair; the projectors in $\mathbb{B}_\Psi$; the branch as data with $E\geq\lvert\vec p\rvert$; the seven-row table with all norms and readings and the fixed-versus-unfixed split; the four-force orthogonality and the potential's representative dependence; the continuity-equation remark; all six "no" limits; the three theorems and both objections; and the four disclaimers.

## Situation in Case of a Chosen Axis

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the time direction of the frame, and the projection read is the sign of the interval.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
