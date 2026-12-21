# __Rotor, Spin, Pair and Carrier: A Survey of the Closure Block (simplified)__

----> <a href="../articles_physics/rotor-spin-pair-and-carrier-a-survey-of-the-closure-block.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A carrier is a nonzero real subspace of the algebra that is invariant and irreducible under one of the algebra's own actions (left multiplication, or conjugation by an invertible element), the spin is the largest weight of that action and not a name, the algebra carries exactly three: $\{0,\tfrac12,1\}$ — and a field takes values not in its carrier but in its closure, the smallest space the field's equation cannot push it out of.

## The Load-Bearing Ideas

### 1. The spin is a spectrum, and the three strings

The weights are the real numbers $\eta$ such that $i\eta$ is an eigenvalue of the generator on the carrier, and the spin is the largest weight, so $2s+1=\dim_{\mathbb{R}}$ relates two readings of one eigenvalue string rather than two independent numbers. Two identities carry every computation:

$$
\vec u\,\tilde\Pi_{\mathrm{id},++}(\vec u)=-i\tilde\Pi_{\mathrm{id},++}(\vec u),\qquad \bigl[\tfrac12\vec u,\vec v\bigr]=\vec u\times\vec v\ \ (\vec v\in\mathfrak{k}),
$$

the first giving the scalar $-\tfrac i2$ on the plane (verified to $8.3\times10^{-17}$), the second the cross product on the vector part (verified to $0$). The commutator consumes the axis twice and the multiplication consumes it once, and that is the factor of two between the two spectra. A weight string that is simple and spaced by one is the string of an irreducible module of complex dimension $2s+1$; $\{0\}$, $\{\pm\tfrac12\}$ and $\{\pm1,0\}$ pass, while a repeated weight is a direct sum, which is what the whole algebra shows, its string being $\pm\tfrac12$ with multiplicity two. The operator of a full rotation is $+1$ on the line and on the vector part and $-1$ on the plane, that is $(-1)^{2s}$ — on the plane a full rotation of space is a half turn of the plane. The quadratic element $C=\sum_{\imath}\tilde S_{\imath}^{2}=\tfrac34e_t$ takes the values $0$, $\tfrac34$ and $2$ on the three modules, which are $s(s+1)$ at $s=0,\tfrac12,1$.

### 2. Three carriers and no more

| carrier | $\dim_{\mathbb{R}}$ | action | weights | closure | $\dim_{\mathbb{R}}$ |
|---|---|---|---|---|---|
| line $\mathbb{R}e_t$ | $1$ | trivial | $0$ | centre $\mathbb{C}e_t$ | $2$ |
| plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u)$ | $2$ | left multiplication by the circle about $\vec u$ | $\pm\tfrac12$ | spinor space $S_+$ | $4$ |
| vector part $\mathfrak{k}$ | $3$ | conjugation | $\pm1,0$ | material sector $\mathbb{B}_\Phi$ | $4$ |

The count is one line of module theory plus one compactness argument. The algebra is $\mathbb{B}\cong M_2(\mathbb{C})$, which is simple, so it has one isomorphism class of simple modules, of complex dimension two, and every finite-dimensional left module is a sum of copies; a one-dimensional module would be a unital algebra map $M_2(\mathbb{C})\to\mathbb{C}$ whose kernel is a two-sided ideal, so zero or everything, neither possible — the left action has no spin zero. The conjugation adds two: $\mathbb{B}=\mathbb{C}e_t\oplus\mathfrak{k}$ with $\mathfrak{k}\cong\mathfrak{sl}_2(\mathbb{C})$, the centre the trivial module of weight $0$ and the traceless part the three-dimensional irreducible one; there is no other, the conjugation being a compact group action whose two summands are the fixed space and its orthogonal complement for the invariant form. A fourth value would need a second simple module, and the algebra has one. Higher spin needs a tensor product, which the algebra does not forbid: spin $2$ is the symmetric traceless square of the vector part, spin $\tfrac32$ the symmetric cube of the plane.

### 3. The closure: two repairs, and one thing not repaired

A carrier is a module and a field takes values in a subspace; the passage is the closure, defined as the smallest invariant space containing the carrier with a further property named by the rule of the case — and that property is not the same in the four cases: being a complex subspace (line), invariance under the whole group (plane), containing both idempotents (spinor space), being the whole eigenspace of the conjugation (vector part).

The first repair is invariance. No real subspace of dimension two is invariant under the whole rotation group: the residual of $L_{\vec w}\Sigma$ on $\Sigma$ for an invertible $\vec w$ perpendicular to the axis is $2.24$ in the Euclidean norm on the eight real coordinates, over one hundred random axes, so the failure is not marginal; the real span of $L_X\Sigma$ over a basis of the algebra has dimension $4$ in every trial, and that span is $S_+$. The plane lacks the transverse direction, not the $i$ — it is a complex line already — so the step is inside the ideal, from one complex line to two, costing two real dimensions.

The second repair is the norm, and it fails at the source: the norm vanishes identically on a minimal left ideal, because every element of an ideal has rank at most one as an endomorphism of the two-dimensional complex module and an element of rank at most one is a zero divisor. Verified on one hundred random elements of each of the two ideals at one hundred random axes: the largest $\lvert N\rvert$ is $1.4\times10^{-15}$. No length, no mass, no normalisation and no probability density from the algebra's own form — at every element, every axis, every point. What the closure supplies instead is a pairing:

$$
N(\tilde\Xi_L+\tilde\Xi_R)=2\,\mathrm{Sc}\bigl(\tilde\Xi_L\tilde\Xi_R^{\natural}\bigr),
$$

verified to $4.4\times10^{-15}$ on one hundred random pairs, with $\tilde\Xi_L\in S_+$ and $\tilde\Xi_R\in S_-$. So the norm of a field is twice its pairing, and the pairing is the only place a norm can live: a mass term of a spin-half field cannot be a modulus of one value, which is zero at every point, but must couple two values. This is the one thing the closure does not repair, and the three carriers behave in three different ways under the operation a field theory needs most: on the centre the norm is a complex square (a modulus on the two real copies, not on the complex plane they span), on the material sector it is real and indefinite (a modulus that can have either sign), and on the ideals it is zero (a modulus only through a pair).

The boundary of the pairing reading: the two ideals are isomorphic copies of one module and the copy index is not a chirality; the chiral pairing is between a value and its conjugate space. The entry claims only the shape — a spin-half mass pairs the two slots of whatever two-slot structure the field is written in.

### 4. The four closures read one at a time

The centre ($\dim_{\mathbb{R}}2$): the smallest complex subspace containing the line is the line plus $ie_t$, and that the result is the whole fixed space of the conjugation is a theorem, not part of the rule; the closure adds one degree of freedom and it is the phase — a real line has a magnitude, a complex line a magnitude and a phase, and a phase is what a charge is.

The spinor space ($\dim_{\mathbb{R}}4$, complex dimension two): a minimal left ideal, no nonzero left subspace of it invariant, carrying the same weights $\pm\tfrac12$; the step adds the transverse direction, which is not a second spin but the same spin in the other basis vector of the module.

The field spaces ($\dim_{\mathbb{R}}8$): the complementary idempotent gives $S_-$, the sum is direct, and one axis gives one field space — the algebra read through that axis's idempotent basis; there is one per unit axis and two axes differing by a sign give the same unordered pair, so the family is indexed by the real projective plane. As sets the members coincide, since each is $\mathbb{B}$; what varies is the splitting — a family of decompositions, not of subspaces; the pair of values is a pair and not two particles, and the axis is a frame and not a datum.

The material sector ($\dim_{\mathbb{R}}4$): the whole $-1$ eigenspace of the star, containing the vector part plus the line $\mathbb{R}(ie_t)$ — a line that is not a second carrier but the degenerate summand, fixed by the action, the same carrier as the line of the centre. This half rather than the Hermitian one because of $(XY)^{*}=Y^{*}X^{*}$, which needs no axis: on $\mathbb{B}_\Phi$ the bracket of two elements stays in the half, on $\mathbb{B}_\Psi$ it does not (the bracket of two random anti-Hermitian elements is anti-Hermitian with defect $0$). The closure adds the time slot — the fourth real dimension, the temporal direction $ie_t$, generator of the central phase and not a state — and the constraint removes it, which is why this is the only closure whose dimension does not equal $2s+1$: on the centre $2$ versus $1$, on the ideal $4$ versus $2$, on the stratum $4$ versus $3$; in the first two cases the closure is complex and its complex dimension is $2s+1$, in the third no complex dimension exists and the identity has no reading at all. The identity is a statement about the carrier, and reading it on the closure either doubles it or fails.

### 5. The field-equation route agrees, and the three are not a direct sum

A free field equation is an operator, and a subspace carries its solutions when the operator maps it into itself. The central second-order operator preserves every subspace closed under real scalars and therefore chooses nothing — the choice is made by the spin; the gradient is an element multiplying on the left, so it preserves exactly the left ideals, and no nonzero subspace of the material sector is a left ideal: if $W\subseteq\mathbb{B}_\Phi$ were one, $iW\subseteq W$ because $i$ is central, but $i\mathbb{B}_\Phi=\mathbb{B}_\Psi$, so $iW\subseteq\mathbb{B}_\Phi\cap\mathbb{B}_\Psi=\{0\}$ and $W=\{0\}$ (verified: a random left multiple of a random anti-Hermitian element leaves the sector by $22.4$) — so a spin-half field cannot be confined to the material sector, whatever the frame, and this is a theorem, not an opinion; the vector potential sits in the sector, preserved by the two-sided action and by real central multiplication, with the constraint removing the temporal slot.

The arithmetic of non-decomposition: the carriers are $1+2+3=6$ real dimensions while the algebra has $8$, and the closures are $2+4+8+4=18$, more than twice the algebra; the eight-real space is the whole algebra, the spinor space one of its summands, and the centre meets the material sector in $\mathbb{R}(ie_t)$. The only two decompositions available are the star's sectors ($4+4$) and the two ideals ($4+4$), and neither is the list of carriers. A model that added the three carriers would have six real dimensions at each event and would not be this algebra; one that added the closures would have eighteen and would not be a space at all.

One asymmetry of the closures: each survives its own operator, but only the field space survives an arbitrary left multiplication, which is what a general coupling would exert — so it is the only one of the three whose home is stable against a coupling operator the algebra can supply.

## What the Article Does Not Claim

- No dynamics: no equation of motion, action or propagation; no mass value — the pairing is a shape and the number is dynamical.
- The label $s$ is the highest weight of the rotation generator; the Lorentz label is a pair and the massless case a helicity.
- No spin–statistics: the split between the associative carrier and the adjoint carriers is algebraic, and the link to Fermi and Bose statistics is a separate theorem.
- The particle match is a label match, not a prediction: the algebra supplies $\{0,\tfrac12,1\}$ and does not select which particle carries which spin; the hadrons of higher spin are composites, and the massless spin-one field keeps two of its three states.
- The closure is not positivity: the material sector is indefinite and the norm on the ideal vanishes; nothing here produces a positive definite form on a carrier.
- No canonical axis: the field family is indexed by the real projective plane and the algebra singles out no member.
- Families, not spaces: the field spaces coincide as sets and differ as splittings.
- One algebra: the classification is for $\mathbb{B}$ alone; copies are not chiral values.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the coordinates in which the article's objects are printed.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. A carrier is an invariant irreducible real subspace under one of the algebra's two actions, its spin is the largest weight of that action, and $2s+1$ counts its real dimension.
2. There are exactly three — the line of dimension one with weight $0$, the plane of dimension two with weights $\pm\tfrac12$, and the vector part of dimension three with weights $\pm1,0$ — because $M_2(\mathbb{C})$ is simple and the conjugation is a compact action.
3. The identities $\vec u\tilde\Pi_{\mathrm{id},++}=-i\tilde\Pi_{\mathrm{id},++}$ and $[\tfrac12\vec u,\vec v]=\vec u\times\vec v$ give the two spectra, and the factor of two between them is the commutator consuming the axis twice.
4. The closure restores invariance — the plane becoming the ideal of dimension four — and restores the norm only as the pairing $N(\tilde\Xi_L+\tilde\Xi_R)=2\mathrm{Sc}(\tilde\Xi_L\tilde\Xi_R^{\natural})$, since a single value of a spin-half field has vanishing norm everywhere, so its mass is a coupling and not a modulus.
5. The three are not a direct sum, the field-equation route names the same three spaces, and the match with the observed spins $\{0,\tfrac12,1\}$ is a match of labels rather than a prediction.

## One-Sentence Version

One algebra of dimension eight carries exactly three elementary spins — $0$, $\tfrac12$, $1$ — as weights of its two own actions, and a field lives in the closure of its carrier, where the half-integer case gains invariance but never a norm for a single value.

## What This Simplification Omits

- The rotor and pair derivations from $SU(2)$ (the Casimir values $-3\mathrm{I}_4$ and $\{0,-2,-2,-2\}$ are quoted only in passing here), the interpretations subsection, the detailed carrier-by-carrier sections, the Summary of Notation and Further Reading.

Kept: the definition of a carrier; the weight definition and $2s+1$; both mechanism identities with their residuals; the irreducible-string criterion and the whole algebra's repeated weight; the full turn; the quadratic element and its three values; the carrier table; the module-theory and compactness halves with the no-one-dimensional-module argument and the no-fourth conclusion; higher spin as tensor products; the closure definition and its four different rules; the invariance failure with $2.24$ and the dimension-$4$ span; the norm failure with $1.4\times10^{-15}$, the pairing formula with $4.4\times10^{-15}$ and the off-diagonal reading with its boundary; the centre's phase; the ideal's transverse direction; the bispinor family and projective-plane indexing; the material sector's bracket closure with defect $0$, the added time slot and the $2$/$4$/$4$ versus $1$/$2$/$3$ mismatch; the equation route with the sector impossibility and $22.4$; the arithmetic $6$ versus $8$ and $18$, the two real decompositions; the coupling asymmetry; every listed limit including the label-match status.
