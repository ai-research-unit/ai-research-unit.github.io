# __Relations between the N Norm and the Regular and Radial Strata: The Partition and the Four Regimes (simplified)__

----> <a href="../articles_physics/relations-between-the-n-norm-and-the-regular-and-radial-strata.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two quadratic conditions — $N\neq0$ (the quaternionic norm, so the element is invertible) and $B^{2}\neq0$ (the square of the vector part, so the two eigenvalues are distinct) — cut the algebra into four regimes $\Sigma_{11}$, $\Sigma_{10}$, $\Sigma_{01}$, $\Sigma_{00}$, and these are exactly the four degeneration patterns a quadratic can show, since the characteristic polynomial is $p_{\tilde Q}(X)=X^{2}-2Q_tX+N$ with discriminant $-4B^{2}$: the norm is the constant term and the vector square is the discriminant.

**The potency names.** One per regime, in the order of the strata $\Sigma_{11},\Sigma_{01},\Sigma_{10},\Sigma_{00}$: **apotent**, **scaled idempotent**, **scaled unipotent**, **nilpotent**.

## The Load-Bearing Ideas

### 1. The two predicates and the four regimes

$$
\Sigma_{11}=\{N\neq0,B^{2}\neq0\},\quad \Sigma_{10}=\{N\neq0,B^{2}=0\},\quad \Sigma_{01}=\{N=0,B^{2}\neq0\},\quad \Sigma_{00}=\{N=0,B^{2}=0\},
$$

that is, with $\mathcal N=\{N=0\}$ the null cone and $\mathcal S=\{B^{2}=0\}$ the non-radial cone, $\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$, $\Sigma_{10}=\mathcal S\setminus\mathcal N$, $\Sigma_{01}=\mathcal N\setminus\mathcal S$, $\Sigma_{00}=\mathcal N\cap\mathcal S$. The partition is by truth values, so it is exhaustive by construction; what needs a theorem is that the four truth values are four degeneration patterns of one quadratic, and that the cones are arranged as stated.

| Regime | Conditions | Spectrum | The element | Name |
|---|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^{2}\neq0$ | two distinct non-zero roots | invertible with two modes | mass in motion |
| $\Sigma_{10}$ | $N\neq0$, $B^{2}=0$ | a double non-zero root | invertible with one mode | the rest frame and the exceptional point |
| $\Sigma_{01}$ | $N=0$, $B^{2}\neq0$ | two distinct roots, one at zero | a zero divisor with two modes | the light ray |
| $\Sigma_{00}$ | $N=0$, $B^{2}=0$ | a double root at zero | a zero divisor with one mode | the vacuum and the nilpotent ladder |

$N=0$ is a root at zero, $B^{2}=0$ a double root, and $\eta_{\pm}=Q_t\pm iB$ are the roots.

### 2. Independence, in two senses

Neither cone contains the other, and two witnesses settle it:

$$
e_t+i\vec e_x\in\Sigma_{01}\ (N=0,\ B^{2}=-1,\ \text{eigenvalues }0,2),\qquad e_t+\vec e_x+i\vec e_y\in\Sigma_{10}\ (N=1,\ B^{2}=0,\ m=(X-1)^{2}),
$$

the first null with a full eigenbasis, the second invertible with none. The conditions are also functionally independent: with $\vec\nabla_\Phi$ the gradient in the eight real coordinates,

$$
\vec\nabla_\Phi N=2(Q_t,Q_x,Q_y,Q_z),\qquad \vec\nabla_\Phi B^{2}=2(0,Q_x,Q_y,Q_z),
$$

proportional only where $Q_t=0$ or the vector part vanishes, so $\tilde Q\mapsto(N,B^{2})$ has rank two except on the hyperplane $Q_t=0$ and on the scalar line, where it has rank one.

Where the walls meet, the identification is exact in both directions:

$$
\mathcal N\cap\mathcal S=\{\tilde Q:\tilde Q^{2}=0\}=\{Q_t=0,\ \vec Q^{2}=0\},
$$

from $\tilde Q^{2}=(Q_t^{2}-B^{2})e_t+2Q_t\vec Q$: a vanishing square with non-zero vector part forces $Q_t=0$ from the vector component and then $B^{2}=0$ from the scalar one, and with zero vector part it is a scalar of square zero, the origin. On the intersection the two cones are tangent — the gradients coincide exactly where $Q_t=0$, so away from the origin both cones are smooth with the same tangent hyperplane, and at the origin both are singular. The reading: at a square-zero element an infinitesimal displacement changes the two invariants by the same amount to first order, so no first-order measurement can tell whether the mass or the splitting has moved. The intersection is not a fifth regime; it is the doubly degenerate stratum on which the two defining equations are dependent.

### 3. The chain of invariants, and where it stops

| Invariant | Data | Number of types | What the types are |
|---|---|---|---|
| norm | $N$ | $2$ | the invertibles and the null cone |
| characteristic polynomial | $(2Q_t,N)$ | $4$ | the four regimes |
| minimal polynomial | $m_{\tilde Q}$ | resolves conditions | the conditions inside $\Sigma_{10}$ and $\Sigma_{00}$ |

The count is of strata, not of values: the norm forgets the trace, the characteristic polynomial forgets the conditions inside the strata, and the minimal polynomial forgets nothing. The four strata are cut by $N$ and $B^2$; inside $\Sigma_{10}$ the condition $\vec Q=0$ separates the scalar elements from the non-scalar elements, and inside $\Sigma_{00}$ it separates the origin from the non-zero nilpotents. These are conditions, not new strata. The chain ends because that is a theorem about polynomials of degree two.

### 4. The two decompositions fail in opposite regimes

| Stratum | Two-term spectral decomposition | Modulus–unit polar decomposition |
|---|---|---|
| $\Sigma_{11}$ | two terms, unique | yes |
| the punctured scalar line | one term | yes |
| the non-scalar part | none | yes |
| $\Sigma_{01}$ | two terms, unique | no |
| the origin | one term | no |
| the non-zero nilpotents | none | no |

The two failures sit in the opposite mixed regimes: the non-scalar part is invertible with no eigenbasis, while a null element with two modes is a zero divisor with no polar decomposition (a modulus would need a square root of zero). Neither failure implies the other.

### 5. The two operators, one predicate each

$$
L_{\tilde Q}(\tilde X)=\tilde Q\tilde X,\qquad \mathrm{Sd}_{\tilde Q}(\tilde X)=\tilde Q\tilde X\tilde Q^{*},\qquad \mathrm{ad}_{\tilde Q}(\tilde X)=\tilde Q\tilde X-\tilde X\tilde Q,
$$

with $L$ the left multiplication, $\mathrm{Sd}$ the sandwich and $\mathrm{ad}$ the derivation. $L_{\tilde Q}$ is singular exactly on the null cone, of rank $2$ off the origin and $0$ at it; $\mathrm{Sd}_{\tilde Q}$ is singular exactly on the null cone, of rank $1$ off the origin and $0$ at it; $\mathrm{ad}_{\tilde Q}$ is nilpotent exactly on the non-radial cone, zero on the scalar line and of index $3$ elsewhere. The sandwich is singular exactly on the norm cone and the derivation is nilpotent exactly on the discriminant cone, so each measures one predicate and is blind to the other.

### 6. Two unipotent motions, and the interval that decides their type

The product of two unipotents leaves its regime, and its type is decided by one complex number:

$$
T=U_+U_-,\qquad U_{+}=e_t+\vec\Pi_{\mathrm{nil},+-},\qquad \vec\Pi_{\mathrm{nil},+-}^{2}=0,\qquad s=\vec\Pi_{\mathrm{nil},+-}\cdot\vec\Pi_{\mathrm{nil},-+},
,\qquad 
T=U_+U_-,\qquad U_{-}=e_t+\vec\Pi_{\mathrm{nil},-+},\qquad \vec\Pi_{\mathrm{nil},-+}^{2}=0,\qquad s=\vec\Pi_{\mathrm{nil},+-}\cdot\vec\Pi_{\mathrm{nil},-+},
$$

$$
Q_t(T)=1-s,\qquad B^{2}(T)=1-Q_t^{2}=s(2-s),\qquad N(T)=1 .
$$

The product is regular except at $s=0$ and $s=2$: elliptic on the interval $0<s<2$, hyperbolic outside it, defective at the two endpoints. The sign of $s$ is not the criterion — a positive pairing gives the elliptic type on $(0,2)$ and the hyperbolic type on $(2,\infty)$. Two worked cases of the same nilpotent pairing: with $s=\tfrac12$ the product is $\tfrac12e_t-\vec e_y-\tfrac{i}{2}\vec e_z$, with $Q_t=\tfrac12$, $B^{2}=\tfrac34$ and $\eta_{\pm}=e^{\pm i\pi/3}$ (elliptic, the sixth roots of unity); with the second nilpotent negated, $s=-\tfrac12$, $Q_t=\tfrac32$, $B^{2}=-\tfrac54$ and $\eta_{\pm}=(3\pm\sqrt{5})/2$ (hyperbolic, real, reciprocal, positive). The two products differ only in the pairing, and that difference is the difference between a rotation and a boost.

The image theorem: every element of the norm-one group except $-e_t$ is a product of two non-trivial unipotents, and every invertible element is a central scalar times an element of the norm-one slice. The mechanism is visible in the invariants: on the slice $B^{2}=1-Q_t^{2}$, and the product law $Q_t=1-s$, $B^{2}=s(2-s)$ is the same relation, so $s=1-Q_t$ reproduces both; the single failing value is $s=2$, that is $Q_t=-1$, where $B^{2}=0$ and the product is defective — the element that squares to $-e_t$, the full turn in the double cover. So the shear set generates the group except at one point.

### 7. What the material slice reaches

The regimes are cut on the complex algebra; a real four-momentum occupies a four-dimensional slice: $\Sigma_{11}$ is a timelike or spacelike momentum with $\vec p\neq0$ ($p_0^{2}\neq\lvert\vec p\rvert^{2}$, $\vec p\neq0$); $\Sigma_{10}$ is the rest line only ($\vec p=0$, $p_0\neq0$), the scalar line being the semisimple face with every basis an eigenbasis; $\Sigma_{01}$ is the light cone without its apex ($p_0^{2}=\lvert\vec p\rvert^{2}$, $\vec p\neq0$), where the element is $\alpha\tilde Q_{\mathrm{id}}$ with $\alpha=2Q_t\neq0$ and spectrum $\{\alpha,0\}$; $\Sigma_{00}$ is the origin only. The non-scalar part of $\Sigma_{10}$ is empty for matter, since a real spatial vector has $B^{2}=\lvert\vec p\rvert^{2}$, a sum of three real squares, isotropic only when it vanishes — the exceptional point is a property of the complexified algebra; and the non-zero nilpotents of $\Sigma_{00}$ are complex isotropic vectors, so no real four-momentum is one.

## The Two Halves of the Four Regimes

**Hermitian ($\mathbb{B}_{\Psi}$).** $\tilde Q=q_t e_t+i\vec q'$ gives $N=q_t^2-|\vec q'|^2$ and $B^2=-|\vec q'|^2$: $\Sigma_{11}$ is $|\vec q'|\neq0$, $q_t^2\neq|\vec q'|^2$; $\Sigma_{10}$ is the scalar line $\vec q'=0$, $q_t\neq0$; $\Sigma_{01}$ is $q_t\neq0$, $|\vec q'|=|q_t|$; $\Sigma_{00}$ is the origin alone.

**Anti-Hermitian ($\mathbb{B}_{\Phi}$).** $\tilde Q=i q'_t e_t+\vec q$ gives $N=|\vec q|^2-q'_t{}^2$ and $B^2=|\vec q|^2$, with the roles exchanged.

Multiplication by $i$ preserves each regime and swaps the halves, since $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$.

**The two slices.** The material slice is the anti-Hermitian half read as four-momentum; the informational slice is the Hermitian half read as a state.

## What the Article Does Not Claim

- The partition is complete and is not a classification up to equivalence: the four regimes are sets, and two elements of one regime can be inequivalent in every other respect; the partition answers two questions and no more.
- A regime is not a phase: no order parameter, no free energy, no continuity — two regimes of different dimension cannot be connected by a path staying inside their union.
- The names do not extend over the complex algebra: *rest frame*, *light ray*, *vacuum* name what the material slice reaches; the non-scalar part and the nilpotent ladder are not matter.
- Independence is a statement about gradients, not causes: the invariants are functionally independent off the square-zero set, not statistically independent, and nothing says a process can change one without the other.
- The product law is not a composition law for regimes: a product of two elements of a regime can lie in another, and two null elements can multiply to zero; the partition is not a congruence of the multiplicative structure.
- The type of the unipotent product is an interval of the complex pairing, not a statement about real light rays, since the material slice has no non-zero nilpotent.
- The two operator loci are loci of linear maps; no norm or rank here is a probability and no index is a charge.

## Five-Sentence Summary

1. The two predicates $N\neq0$ and $B^{2}\neq0$ give four regimes, because the characteristic polynomial has $N$ as constant term and $-4B^{2}$ as discriminant, so its four degeneration patterns are mass in motion, the rest frame and exceptional point, the light ray, and the vacuum with its nilpotent ladder.
2. Neither cone contains the other — $e_t+i\vec e_x$ is null with two modes, $e_t+\vec e_x+i\vec e_y$ invertible with none — and the gradients show functional independence except on $Q_t=0$ and the scalar line.
3. The two walls meet exactly on the square-zero elements and are tangent there away from the origin, so no first-order measurement separates a change of mass from a change of splitting.
4. Three invariants give two, four and six types, the two decompositions fail in opposite mixed regimes, and the sandwich is singular exactly on the norm cone while the derivation is nilpotent exactly on the discriminant cone.
5. A product of two unipotents has $Q_t=1-s$ and $B^{2}=s(2-s)$, elliptic for $0<s<2$ and hyperbolic outside, and the norm-one group is generated by such products except at the full turn $-e_t$.

## One-Sentence Version

Two quadratic conditions, invertibility and distinct eigenvalues, cut the algebra into four kinematic regimes whose walls are tangent on the square-zero set, and the whole structure is the four degeneration patterns of one quadratic.

## What This Simplification Omits

- The four-regime table's dimension column and proofs, the readings I.10.a to I.10.l, the Summary of Notation and Further Reading, and the four-regime section's prose per regime (only the distinguishing sentences are kept).

Kept: the four regime definitions with cone notation; the four-regime table with spectra and names; both independence witnesses with their spectra and minimal polynomial; both gradients with the rank statement; the square-zero identification with the $\tilde Q^{2}$ identity and the two-direction argument; the tangency and its first-order reading; the chain table with the three forgetting statements and the two splits; the two-decomposition table with the opposite-failure reading; the three operators with their loci and ranks; the unipotent product with $s$, the interval, the endpoint defect, the sign warning, both worked cases, and the image theorem with the $s=2$ exception; the material-slice readings with the emptiness of the non-scalar part and the nilpotent ladder.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the partition's two invariants, and the projection read is the regime.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
