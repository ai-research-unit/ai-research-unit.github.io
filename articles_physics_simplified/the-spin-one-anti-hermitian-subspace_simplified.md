# __Introduction to the Spin-One Anti-Hermitian Subspace (simplified)__

----> <a href="../articles_physics/the-spin-one-anti-hermitian-subspace.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spin-one carrier is the vector part $\mathfrak{k}=\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z$ (the real span of the three pure units, real dimension three), on which the group acts by the two-sided adjoint action, so the commutator $[\tfrac12\vec u,\vec v]=\vec u\times\vec v$ cancels the half and the weights are $\pm1$ and $0$ — but a boost carries the triple out of itself, so its closure is the material sector $\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathfrak{k}$ (real dimension four), the triple plus one singlet.

**The potency names.** The carrier meets all four classes: **apotent**, **scaled idempotent**, **scaled unipotent** and **nilpotent**.

## The Load-Bearing Ideas

### 1. The triple, the action and the weights

The group is the unit-norm elements and the action is

$$
X\longmapsto\operatorname{Ad}_U(X)=U\,X\,U^{*},\qquad N(U)=1,
$$

a rotation when $U$ is a real unit quaternion and something else when $U$ carries the central imaginary. A rotation rotor is $\tilde u_{\mathrm r}=\exp(\theta_{\mathrm{rot}} A(\vec u))$ with $A(\vec u)=\tfrac12\vec u$, and the derived operator on the triple is the commutator. The identity that removes the computation:

$$
\bigl[\tfrac12\vec u,\vec v\bigr]=\tfrac12(\vec u\vec v-\vec v\vec u)=\vec u\times\vec v,
$$

residual $0$ over one hundred random pairs — the half in the generator is cancelled by the factor two in the commutator, and this holds at every axis. The cross product with a unit vector annihilates the axis and quarter-turns the plane perpendicular to it, so with $\vec u_2,\vec u_3$ an oriented orthonormal pair completing the axis the eigenvectors are $\varepsilon_\pm=(\vec u_2\pm i\vec u_3)/\sqrt2$ with weights $\pm1$ and the axis with weight $0$. The weights are $\pm1,0$, the spin is $1$, $2s+1=\dim_{\mathbb{R}}$ reads $3=3$, and a full turn acts as $+\mathrm{id}$, while the kernel of the map to the rotations, $\{\pm e_t\}$, acts trivially.

### 2. Why the action is two-sided, and what that costs

The same generator acts on the spin-half carrier by a single multiplication and on the triple by the commutator: the two spectra are $\{\pm\tfrac12\}$ and $\{\pm1,0\}$, in the ratio two. The commutator consumes the axis twice, once on each side of the product, and a single multiplication consumes it once. The cost is that a two-sided action needs the inverse, hence an invertible norm, while a one-sided action needs only a product — so the triple is the carrier on which the group acts by an automorphism and the plane the carrier on which it acts from one side only.

Where the automorphism stops: $\operatorname{Ad}_U$ is multiplicative only when $U^{*}U=e_t$, which holds for rotation rotors and fails for boosts. For a boost of rapidity $\theta_{\mathrm{rap}}$ along $\vec u_{\mathrm b}$,

$$
U^{*}U=\cosh\theta_{\mathrm{rap}}e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm b},
$$

verified to $6.3\times10^{-16}$, so $\operatorname{Ad}_B(XY)$ and $\operatorname{Ad}_B(X)\operatorname{Ad}_B(Y)$ differ by that factor. The action is nevertheless a group action and it preserves the sector and the norm; the word conjugation suggests an automorphism and, for a boost, the suggestion is false.

### 3. The triple is not invariant, and the closure is the material sector

A rotation keeps the triple (residual $2.2\times10^{-16}$ over one hundred random vectors). A boost does not. With $U_{\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ Hermitian of unit norm, the action being $X\mapsto U_{\mathrm b}XU_{\mathrm b}$, a boost along $\vec e_z$ gives

$$
\operatorname{Ad}_{U_{\mathrm b}}(\vec e_x)=\vec e_x,\qquad \operatorname{Ad}_{U_{\mathrm b}}(\vec e_y)=\vec e_y,
$$

verified to $6.7\times10^{-16}$, while on the axis

$$
\operatorname{Ad}_{U_{\mathrm b}}(\vec e_z)=\cosh\theta_{\mathrm{rap}}\vec e_z-i\sinh\theta_{\mathrm{rap}},\qquad \operatorname{Ad}_{U_{\mathrm b}}(ie_t)=i\cosh\theta_{\mathrm{rap}}e_t-\sinh\theta_{\mathrm{rap}}\vec e_z,
$$

both verified to $4.4\times10^{-16}$ over one hundred rapidities: a pure vector becomes a sum of a pure vector and a multiple of $ie_t$, so the image leaves the triple but stays in the sector — the boost of the four-vector basis, with the time slot and the axis slot mixing hyperbolically.

The failure is not small and not removable by a frame choice: a vector parallel to the axis of length $r$ acquires a scalar of magnitude $r\sinh\theta_{\mathrm{rap}}$ and keeps $r\cosh\theta_{\mathrm{rap}}$ along the axis. The repair is forced because the image lies in the span of the triple and the line $\mathbb{R}(ie_t)$, which is closed:

$$
\mathfrak{k}\subset\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathfrak{k},
$$

of real dimension four, the smallest subspace containing the triple and stable under the whole group — the same mechanism as in the spin-half case, where two real dimensions were added, here one, and the resulting space is the material sector. The added direction is the central generator $ie_t$, not the identity: $e_t$ lies in the other half, so the closure is not the triple with a label attached but the triple with one more generator that the group needs in order to close.

### 4. The two numbers: one measures the mass, the other the motion

| Quantity | On the triple $\mathfrak{k}$ | On the closure $\mathbb{B}_\Phi$ |
|---|---|---|
| norm | $\lvert\vec v\rvert^{2}$, positive definite; least value on the unit sphere is $1$ | $\lvert\vec v\rvert^{2}-q_t'^{2}$, signs $(3,1)$; $-q_t'^{2}$ on the added line |
| vector square | $\lvert\vec v\rvert^{2}$, positive | $\lvert\vec v\rvert^{2}$, zero only on the added line |
| spectrum | real | $i(q_t'\pm\lvert\vec v\rvert)$ |
| region away from the origin | $\Sigma_{11}$ | all four |

For real $q_t'$ and real $\vec v$,

$$
N(iq_t'+\vec v)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=(iq_t')^{2}+\lvert\vec v\rvert^{2}=\lvert\vec v\rvert^{2}-q_t'^{2},
$$

a real number, residual $0$ over one hundred random sector elements; on the imaginary triple $i\mathfrak{k}$ it is $-\lvert\vec v\rvert^{2}$, negative definite, to $0$ over one hundred draws. The square of the vector part is $B^{2}=\lvert\vec v\rvert^{2}$, non-negative, so the Non-Radial locus of the sector is the added line alone. One invariant measures the mass and the other the motion, both are real numbers, and no other carrier has that. Every nonzero element of the triple has $N\neq0$ and $B^{2}\neq0$, so the triple without its origin lies in $\Sigma_{11}$, the region the corpus names mass in motion — the centre confines itself to $\Sigma_{10}$ and the plane to $\Sigma_{01}$, so the triple is the third and last of the three and completes the sequence in which the two predicates are repaired one at a time.

### 5. The two namings: three dimensions and four

The carrier of the spin is the triple, of real dimension three, fixed by $2s+1=\dim_{\mathbb{R}}$; the carrier of the amplitude is the sector, of real dimension four, fixed by the requirement that a field's amplitude be a four-vector. The two are nested and differ by one real dimension, and the difference is exactly the degree of freedom that the field equation's constraint removes: the Lorenz condition removes the time slot — the singlet the adjoint action annihilates — leaving the triple,

$$
\dim_{\mathbb{R}}\mathbb{B}_\Phi-1=3=\dim_{\mathbb{R}}\mathfrak{k},
$$

and the mass removes another, so the sequence of counts is $4\to3\to2$: four components in the potential, three physical states for a massive boson, two for a massless one. Each step is an equation rather than a convention. Naming either object the carrier is a convention with a warrant — with the other half named, the types, the weights $\{0,\pm1\}$ and the spin would be unchanged — and this entry keeps both namings and states the difference rather than choosing one and hiding the other.

The sector is not the carrier's double: the fourth dimension is a different object, of different signs, carrying a different weight string and fixed by the rotations; the closure adds a singlet, the carrier is the triplet. The reach differs too: the triple lies entirely in $\Sigma_{11}$, while the sector meets all four — the line away from the origin in $\Sigma_{10}$, the cone in $\Sigma_{01}$, the origin in $\Sigma_{00}$, the interior in $\Sigma_{11}$ — so the triple is the carrier of one regime and the sector the carrier of the classification.

### 6. The sign is a convention, and it is the whole causal structure

The interval of the closure is indefinite because one term carries $i$:

$$
N(iq_t'+\vec v)=-q_t'^{2}+\lvert\vec v\rvert^{2},
$$

the $i$ being what makes the time term negative while the three space terms are positive; with a real $q_t'$ in place of $iq_t'$ the same space would carry a Euclidean four-coordinate geometry and no cone at all. The placement of the central imaginary on the time slot is a convention of the corpus, not a theorem of the algebra: the other half gives $\mathbb{B}_\Psi=\mathbb{R}e_t\oplus i\mathfrak{k}$ with $N(q_t'+i\vec v)=q_t'^{2}-\lvert\vec v\rvert^{2}$, signs $(1,3)$, and a real spectrum $q_t'\pm\lvert\vec v\rvert$ instead of an imaginary one. Both halves are equally indefinite and both carry a cone; what differs is which triple is real, and the carrier is the real one. The convention changes the sign of the norm and with it the causal reading, but not the dimensions, the bracket, the weights, the invariance of the sector or the two-to-one cover. The Lorentzian signs are what make the light cone exist, and the light cone is what makes the causal structure, the mass shell and the speed limit exist — all of that follows from one sign, and the sign from one placement of $i$; the framework derives the signs from the convention and the convention from nothing.

## What the Article Does Not Claim

- No dynamics: no field equation, no Lagrangian, no solution; the Proca equation, the Lorenz condition and the mass shell are cited as users of the carrier.
- The signs $(3,1)$ follow from writing the time slot as $iq_t'$ and not from the algebra; a reader who wants a Euclidean four-space can have one by moving the $i$, and the carrier of the spin is unaffected.
- The identification of the triple with the three polarizations is an interpretation, supported by the corpus's Proca and Maxwell articles and not a theorem of the algebra; so is naming the fourth direction time — nothing distinguishes the scalar line from the three vector lines except the sign of the square.
- The carrier is not the field strength: the potential takes values in the sector, the field strength in the complexified vector part of real dimension six.
- No interaction, no coupling; and the corpus's ceiling on enlarging the carrier stands.
- No quantisation: the weight operator is a classical Hermitian operator on a complexified real vector space, its eigenvalues are integers, and there is no Hilbert space, commutation relation or normal ordering — the integers come from the geometry of the commutator, not from a quantisation rule.
- No spin–statistics: $(-1)^{2s}=+1$ is a statement about the action of a full turn on the carrier, not about statistics.
- No statement about which particles exist.
- The list of three carriers is finite by the classification, not by survey; the ideals are two further subspaces of real dimension four, irreducible under the left action but reducible for the adjoint.

## Five-Sentence Summary

1. The spin-one carrier is the three-dimensional real vector part, on which the group acts by the two-sided adjoint action, and the identity $[\tfrac12\vec u,\vec v]=\vec u\times\vec v$ cancels the half so that the weights are $\pm1$ and $0$, the spin is $1$ and a full turn acts as $+\mathrm{id}$.
2. The two-sided action needs the inverse where the one-sided action of the spin-half plane needed only a product, which is why the same generator gives twice the weights and why the action is an automorphism for rotations but not for boosts, where $U^{*}U=\cosh\theta_{\mathrm{rap}}e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm b}$.
3. A boost sends the axis to $\cosh\theta_{\mathrm{rap}}\vec e_z-i\sinh\theta_{\mathrm{rap}}$, so the triple leaves itself and the forced closure adds the one real dimension $\mathbb{R}(ie_t)$, giving the four-dimensional material sector.
4. On the closure the norm is $\lvert\vec v\rvert^{2}-q_t'^{2}$ of signs $(3,1)$ and the vector square is $\lvert\vec v\rvert^{2}$, so one invariant measures the mass and the other the motion, and the triple away from the origin is $\Sigma_{11}$.
5. The carrier of the spin is the triple and the carrier of the amplitude is the sector, the difference being the constraint's one degree of freedom in the chain $4\to3\to2$, and the indefinite signs follow from the conventional placement of the central imaginary on the time slot rather than from the algebra.

## One-Sentence Version

Spin one is the three-dimensional vector part on which the group acts twice, so the half cancels into integer weights, and the boost that breaks the triple forces the closure to the material sector, where one real invariant measures mass and the other motion.

## What This Simplification Omits

- The weight-basis expressions beyond $\varepsilon_\pm$, the interpretations subsection, the residual bookkeeping of the companion articles, the Summary of Notation and Further Reading.

Kept: the adjoint action and its domain; the generator and the commutator identity with its residual; the eigenvector basis, the weights, $2s+1=3$, the full turn and the kernel; the two-sided/one-sided comparison with the ratio two and the inverse requirement; the $U^{*}U$ factor with its residual and the automorphism caveat; the rotation residual, both boost displays with their residuals, the transverse lines and the failure's size $r\sinh\theta_{\mathrm{rap}}$ and $r\cosh\theta_{\mathrm{rap}}$; the closure with $\mathbb{R}(ie_t)$ and the reason it is not $e_t$; the norm computation with its residual, the imaginary-triple value, the $(3,1)$ signs, $B^{2}$, the degenerate line, $\Sigma_{11}$ and the relation to the other two carriers; the two namings with the Lorenz condition and the chain $4\to3\to2$; the sector-versus-triple distinction and the four regions; the sign convention with both halves' signs and spectra, the light-cone consequence and the limit that the convention is underived.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
