# __Introduction to the Four Strata of N-Regularity and Radiality (simplified)__

----> <a href="../articles_physics/introduction-to-the-four-strata-of-n-regularity-and-radiality.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two quadratic conditions — $N\neq0$ (the quaternionic norm, so the element is invertible) and $B^{2}\neq0$ (the square of the vector part, so the two eigenvalues are distinct) — cut the algebra into four regimes $\Sigma_{11}$, $\Sigma_{10}$, $\Sigma_{01}$, $\Sigma_{00}$, and these are exactly the four degeneration patterns a quadratic can show, since the characteristic polynomial is $p_{\tilde Q}(X)=X^{2}-2Q_tX+N$ with discriminant $-4B^{2}$: the norm is the constant term and the vector square is the discriminant.
**The potency names.** One per regime, in the order of the strata $\Sigma_{11},\Sigma_{01},\Sigma_{10},\Sigma_{00}$: **apotent**, **scaled idempotent**, **scaled unipotent**, **nilpotent**.

**The second reading.** On each of the two indefinite slices the partition by the two invariants has four cells of real dimensions $4$, $3$, $1$ and $0$, in the order $\Sigma_{11}$, $\Sigma_{01}$, $\Sigma_{10}$, $\Sigma_{00}$; the first predicate is invertibility and the second is *having a direction*, which reads as momentum on the material slice and as polarisation on the state slice, so the mass is a modulus on one branch of one cell and purity is the vanishing of the same norm on the other slice. The normalized state slice is three-dimensional and carries three of the four cells, not four.
**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$; $N=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ the norm; $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ the square of the vector part; $\Sigma_{ij}$ the sector with $N\neq0$ for $i=1$ and $B^{2}\neq0$ for $j=1$; $\mathbb{B}_{\Phi}$ the material slice $\tilde P_\Phi=i p_0e_t+\vec p$; $\mathbb{B}_{\Psi}$ the informational slice $\tilde H_\Psi=h_te_t+i\vec h$, with state $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s)$; $\mathbb{B}_{H}$ the real quaternions $h_te_t+\vec v$; $\vec n$ a real unit vector; $S_{\mathrm{lin}}$ the linear entropy.

**The third reading.** The algebra is the disjoint union of its group of invertibles $\mathbb{B}^{\times}=\{\langle\tilde Q\rangle_{\natural}\neq0\}$ and its zero-divisor cone $\mathcal{N}=\{\langle\tilde Q\rangle_{\natural}=0\}$, so that invertibility is the algebraic form of reversibility, the cone is the wall at which a multiplication stops being reversible, and the orders are the discrete skeletons on which the continuous group is replaced by a finite one.

## The Partition and the Four Regimes

### The Load-Bearing Ideas

#### 1. The two predicates and the four regimes

$$
\Sigma_{11}=\{N\neq0,B^{2}\neq0\},\quad \Sigma_{10}=\{N\neq0,B^{2}=0\},\quad \Sigma_{01}=\{N=0,B^{2}\neq0\},\quad \Sigma_{00}=\{N=0,B^{2}=0\},
$$

that is, with $\mathcal N=\{N=0\}$ the N-null cone and $\mathcal S=\{B^{2}=0\}$ the non-radial cone, $\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$, $\Sigma_{10}=\mathcal S\setminus\mathcal N$, $\Sigma_{01}=\mathcal N\setminus\mathcal S$, $\Sigma_{00}=\mathcal N\cap\mathcal S$. The partition is by truth values, so it is exhaustive by construction; what needs a theorem is that the four truth values are four degeneration patterns of one quadratic, and that the cones are arranged as stated.

| Regime | Conditions | Spectrum | The element | Name |
|---|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^{2}\neq0$ | two distinct non-zero roots | invertible with two modes | mass in motion |
| $\Sigma_{10}$ | $N\neq0$, $B^{2}=0$ | a double non-zero root | invertible with one mode | the rest frame and the exceptional point |
| $\Sigma_{01}$ | $N=0$, $B^{2}\neq0$ | two distinct roots, one at zero | a zero divisor with two modes | the light ray |
| $\Sigma_{00}$ | $N=0$, $B^{2}=0$ | a double root at zero | a zero divisor with one mode | the vacuum and the nilpotent ladder |

$N=0$ is a root at zero, $B^{2}=0$ a double root, and $\eta_{\pm}=Q_t\pm iB$ are the roots.

#### 2. Independence, in two senses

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

from $\tilde Q^{2}=(Q_t^{2}-B^{2})e_t+2Q_t\vec Q$: a vanishing square with non-zero vector part forces $Q_t=0$ from the vector component and then $B^{2}=0$ from the scalar one, and with zero vector part it is a scalar of square zero, the origin. On the intersection the two cones are tangent — the gradients coincide exactly where $Q_t=0$, so away from the origin both cones are smooth with the same tangent hyperplane, and at the origin both are singular. The reading: at a square-zero element an infinitesimal displacement changes the two invariants by the same amount to first order, so no first-order measurement can tell whether the mass or the splitting has moved. The intersection is not a fifth regime; it is the doubly N-null stratum on which the two defining equations are dependent.

#### 3. The chain of invariants, and where it stops

| Invariant | Data | Number of types | What the types are |
|---|---|---|---|
| norm | $N$ | $2$ | the invertibles and the N-null cone |
| characteristic polynomial | $(2Q_t,N)$ | $4$ | the four regimes |
| minimal polynomial | $m_{\tilde Q}$ | resolves conditions | the conditions inside $\Sigma_{10}$ and $\Sigma_{00}$ |

The count is of strata, not of values: the norm forgets the trace, the characteristic polynomial forgets the conditions inside the strata, and the minimal polynomial forgets nothing. The four strata are cut by $N$ and $B^2$; inside $\Sigma_{10}$ the condition $\vec Q=0$ separates the scalar elements from the non-scalar elements, and inside $\Sigma_{00}$ it separates the origin from the non-zero nilpotents. These are conditions, not new strata. The chain ends because that is a theorem about polynomials of degree two.

#### 4. The two decompositions fail in opposite regimes

| Stratum | Two-term spectral decomposition | Modulus–unit polar decomposition |
|---|---|---|
| $\Sigma_{11}$ | two terms, unique | yes |
| the punctured scalar line | one term | yes |
| the non-scalar part | none | yes |
| $\Sigma_{01}$ | two terms, unique | no |
| the origin | one term | no |
| the non-zero nilpotents | none | no |

The two failures sit in the opposite mixed regimes: the non-scalar part is invertible with no eigenbasis, while an N-null element with two modes is a zero divisor with no polar decomposition (a modulus would need a square root of zero). Neither failure implies the other.

#### 5. The two operators, one predicate each

$$
L_{\tilde Q}(\tilde X)=\tilde Q\tilde X,\qquad \mathrm{Sd}_{\tilde Q}(\tilde X)=\tilde Q\tilde X\tilde Q^{*},\qquad \mathrm{ad}_{\tilde Q}(\tilde X)=\tilde Q\tilde X-\tilde X\tilde Q,
$$

with $L$ the left multiplication, $\mathrm{Sd}$ the sandwich and $\mathrm{ad}$ the derivation. $L_{\tilde Q}$ is singular exactly on the N-null cone, of rank $2$ off the origin and $0$ at it; $\mathrm{Sd}_{\tilde Q}$ is singular exactly on the N-null cone, of rank $1$ off the origin and $0$ at it; $\mathrm{ad}_{\tilde Q}$ is nilpotent exactly on the non-radial cone, zero on the scalar line and of index $3$ elsewhere. The sandwich is singular exactly on the norm cone and the derivation is nilpotent exactly on the discriminant cone, so each measures one predicate and is blind to the other.

#### 6. Two unipotent motions, and the interval that decides their type

The product of two unipotents leaves its regime, and its type is decided by one complex number:

$$
T=U_+U_-,\qquad U_{+}=e_t+\vec\Pi_{\mathrm{nil},+-},\qquad \vec\Pi_{\mathrm{nil},+-}^{2}=0,\qquad s=\vec\Pi_{\mathrm{nil},+-}\cdot\vec\Pi_{\mathrm{nil},-+},
,\qquad 
T=U_+U_-,\qquad U_{-}=e_t+\vec\Pi_{\mathrm{nil},-+},\qquad \vec\Pi_{\mathrm{nil},-+}^{2}=0,\qquad s=\vec\Pi_{\mathrm{nil},+-}\cdot\vec\Pi_{\mathrm{nil},-+},
$$

$$
Q_t(T)=1-s,\qquad B^{2}(T)=1-Q_t^{2}=s(2-s),\qquad N(T)=1 .
$$

The product is N-regular except at $s=0$ and $s=2$: elliptic on the interval $0<s<2$, hyperbolic outside it, defective at the two endpoints. The sign of $s$ is not the criterion — a positive pairing gives the elliptic type on $(0,2)$ and the hyperbolic type on $(2,\infty)$. Two worked cases of the same nilpotent pairing: with $s=\tfrac12$ the product is $\tfrac12e_t-\vec e_y-\tfrac{i}{2}\vec e_z$, with $Q_t=\tfrac12$, $B^{2}=\tfrac34$ and $\eta_{\pm}=e^{\pm i\pi/3}$ (elliptic, the sixth roots of unity); with the second nilpotent negated, $s=-\tfrac12$, $Q_t=\tfrac32$, $B^{2}=-\tfrac54$ and $\eta_{\pm}=(3\pm\sqrt{5})/2$ (hyperbolic, real, reciprocal, positive). The two products differ only in the pairing, and that difference is the difference between a rotation and a boost.

The image theorem: every element of the norm-one group except $-e_t$ is a product of two non-trivial unipotents, and every invertible element is a central scalar times an element of the norm-one slice. The mechanism is visible in the invariants: on the slice $B^{2}=1-Q_t^{2}$, and the product law $Q_t=1-s$, $B^{2}=s(2-s)$ is the same relation, so $s=1-Q_t$ reproduces both; the single failing value is $s=2$, that is $Q_t=-1$, where $B^{2}=0$ and the product is defective — the element that squares to $-e_t$, the full turn in the double cover. So the shear set generates the group except at one point.

#### 7. What the material slice reaches

The regimes are cut on the complex algebra; a real four-momentum occupies a four-dimensional slice: $\Sigma_{11}$ is a timelike or spacelike momentum with $\vec p\neq0$ ($p_0^{2}\neq\lvert\vec p\rvert^{2}$, $\vec p\neq0$); $\Sigma_{10}$ is the rest line only ($\vec p=0$, $p_0\neq0$), the scalar line being the semisimple face with every basis an eigenbasis; $\Sigma_{01}$ is the light cone without its apex ($p_0^{2}=\lvert\vec p\rvert^{2}$, $\vec p\neq0$), where the element is $\alpha\tilde Q_{\mathrm{id}}$ with $\alpha=2Q_t\neq0$ and spectrum $\{\alpha,0\}$; $\Sigma_{00}$ is the origin only. The non-scalar part of $\Sigma_{10}$ is empty for matter, since a real spatial vector has $B^{2}=\lvert\vec p\rvert^{2}$, a sum of three real squares, null only when it vanishes — the exceptional point is a property of the complexified algebra; and the non-zero nilpotents of $\Sigma_{00}$ are complex null vectors, so no real four-momentum is one.

### The Two Strata of the Zero-Divisor Cone

**Claim.** The zero-divisor cone $\mathcal{N}=\{N=0\}$ has exactly two strata: the non-trivial idempotents ($B^2=-\tfrac14\neq0$, spectrum $\{1,0\}$) and the non-zero nilpotents ($B^2=0$, spectrum $\{0\}$). One spectral condition separates them.

- Every non-trivial idempotent and every non-zero nilpotent has $N=0$: both are zero divisors.
- The idempotent has $B^2=-\tfrac14$; the nilpotent has $B^2=0$.
- The Hermitian sector holds the projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u)$; neither pure sector holds a non-zero nilpotent.
- The null field $\tilde F=i\vec E-\vec B$ is the field reading of the nilpotent stratum.

| question | answer |
| --- | --- |
| the two strata | idempotents ($B^2\neq0$) and nilpotents ($B^2=0$) |
| the common condition | $N=0$, the zero-divisor cone |
| in the anti-Hermitian sector | only the origin |
| in the Hermitian sector | the projectors $\tfrac12(e_t\pm i\vec u)$ |

### The Two Halves of the Four Regimes

**Hermitian ($\mathbb{B}_{\Psi}$).** $\tilde Q=q_t e_t+i\vec q'$ gives $N=q_t^2-|\vec q'|^2$ and $B^2=-|\vec q'|^2$: $\Sigma_{11}$ is $|\vec q'|\neq0$, $q_t^2\neq|\vec q'|^2$; $\Sigma_{10}$ is the scalar line $\vec q'=0$, $q_t\neq0$; $\Sigma_{01}$ is $q_t\neq0$, $|\vec q'|=|q_t|$; $\Sigma_{00}$ is the origin alone.

**Anti-Hermitian ($\mathbb{B}_{\Phi}$).** $\tilde Q=i q'_t e_t+\vec q$ gives $N=|\vec q|^2-q'_t{}^2$ and $B^2=|\vec q|^2$, with the roles exchanged.

Multiplication by $i$ preserves each regime and swaps the halves, since $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$.

**The two slices.** The material slice is the anti-Hermitian half read as four-momentum; the informational slice is the Hermitian half read as a state.

## The Two Indefinite Slices, Dimensions, Mass and Purity

### The Load-Bearing Ideas

#### 1. Two equations, four cells, one identity

$N$ and $B^{2}$ differ by the square of the scalar part, $N-B^{2}=Q_t^{2}$, so they are independent exactly where $Q_t\neq0$. The four combinations of their vanishing are the four strata. On $\mathbb{B}_{\Phi}$ the scalar is $Q_t=i p_0$, so $N=-p_0^{2}+\lvert\vec p\rvert^{2}$ and $B^{2}=\lvert\vec p\rvert^{2}$; on $\mathbb{B}_{\Psi}$ the scalar is real, $Q_t=h_t$, and $Q_{\imath}=i h_{\imath}$, so $N=h_t^{2}-\lvert\vec h\rvert^{2}$ and $B^{2}=-\lvert\vec h\rvert^{2}$.

#### 2. The count falls because one complex equation becomes one real equation

On the algebra $N=0$ is one complex equation, that is two real equations, and its zero set has real dimension six. On a slice where $N$ is real it is one real equation and its zero set has real dimension three. The spectral condition trades places: $B^{2}=0$ goes from codimension two on the algebra to codimension three on the slice, because there it is one polynomial, $\lvert\vec p\rvert^{2}=0$, whose gradient vanishes wherever it vanishes, so its zero set is the single point $\vec p=0$ with the energy left free. The four cells of the material slice therefore have dimensions $4$, $3$, $1$ and $0$.

#### 3. The four strata of the material slice

| sector | condition | set | real dimension | spectrum |
| --- | --- | --- | --- | --- |
| $\Sigma_{11}$ | $\vec p\neq0$, $p_0^{2}\neq\lvert\vec p\rvert^{2}$ | off the cone and the rest line, open and dense | $4$ | $\{i(p_0+\lvert\vec p\rvert),i(p_0-\lvert\vec p\rvert)\}$ |
| $\Sigma_{01}$ | $\vec p\neq0$, $p_0^{2}=\lvert\vec p\rvert^{2}$ | light cone without the apex | $3$ | $\{2ip_0,0\}$ |
| $\Sigma_{10}$ | $\vec p=0$, $p_0\neq0$ | rest line without the origin | $1$ | $\{ip_0,ip_0\}$ |
| $\Sigma_{00}$ | $\vec p=0$, $p_0=0$ | the origin | $0$ | $\{0,0\}$ |

The light cone without its apex is $\Sigma_{01}$: the massless four-momenta, with one coordinate for the energy and two for the direction. A ray is one half-line of it, not the stratum. The apex is the zero momentum, the only element of the slice that satisfies both conditions. The rest line is $\Sigma_{10}$. The open cell contains both the timelike branch $N<0$ and the spacelike one $N>0$.

#### 4. The reading: mass is one branch, not the sector

On the timelike branch $N=-m^{2}$; on the spacelike branch $N=\ell^{2}$, a proper length squared. Both branches are in $\Sigma_{11}$, so *N-Regular and Radial* is not the word *massive*; it is *off the light cone and in motion*. The mass is the modulus of the norm on one half of one cell. The massless limit sends $m\to0$ and the element to the boundary $\Sigma_{01}$, where the momentum stops being invertible.

#### 5. The second predicate is a direction

$B^{2}\neq0$ is the non-vanishing of the vector part. On matter the vector part is the momentum, and its non-vanishing is motion. On a state the vector part is the Bloch vector, and its non-vanishing is polarisation. On both slices the spectral consequence is the same: two distinct eigenvalues. In $\Sigma_{10}$ the vector part is zero, the two eigenvalues coincide, and the element is a rest frame on one slice and a maximally mixed state on the other.

#### 6. The same table on the state slice: purity

With $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s)$ and $\lvert\vec s\rvert\le1$,

$$
N=\tfrac14\left(1-\lvert\vec s\rvert^{2}\right),\qquad B^{2}=-\tfrac14\lvert\vec s\rvert^{2},\qquad S_{\mathrm{lin}}=2N .
$$

So $\Sigma_{11}$ is the interior of the Bloch ball, mixed and polarised; $\Sigma_{10}$ is its centre, the maximally mixed state with no direction; $\Sigma_{01}$ is its boundary, the pure states; and $\Sigma_{00}$ is the zero element, which the normalization removes from the state slice. The full slice $\mathbb{B}_{\Psi}$ carries all four; the state slice is the three-dimensional subset $h_t=\tfrac12$ and carries three. The norm that is minus a mass squared on one slice is half the linear entropy on the other.

#### 7. One table, two readings

Multiplication by $i$ exchanges the slices and flips both invariants, $N(i\tilde Q)=-N(\tilde Q)$ and $B^{2}(i\tilde Q)=-B^{2}(\tilde Q)$, leaving both zero sets alone. So the partition is one partition and the two physical columns are two readings of it.

| | $B^{2}\neq0$: a direction | $B^{2}=0$: no direction |
| --- | --- | --- |
| $N\neq0$: invertible | mass in motion ($\mathbb{B}_{\Phi}$); mixed and polarised ($\tilde{Ϛ}_\Psi$) | the rest frame ($\mathbb{B}_{\Phi}$); the maximally mixed state ($\tilde{Ϛ}_\Psi$) |
| $N=0$: not invertible | the light ray ($\mathbb{B}_{\Phi}$); the pure state ($\tilde{Ϛ}_\Psi$) | the zero momentum ($\mathbb{B}_{\Phi}$); the zero element, outside the state slice |

The projector of a null momentum, $\tfrac12(e_t-i\vec n)$, is Hermitian: the light ray and the pure state are one stratum seen on the two slices.

#### 8. Nullness is not radiation

A massless momentum is in $\Sigma_{01}$: $N=0$, $B^{2}\neq0$, spectrum $\{2ip_0,0\}$. A null field strength $\tilde F=i\vec E-\vec B$ is pure, so $N=B^{2}=\vec F\cdot\vec F$; its nullness is $\lvert\vec E\rvert=\lvert\vec B\rvert$ and $\vec E\cdot\vec B=0$, which puts it in $\Sigma_{00}$ with $\tilde F^{2}=0$ and spectrum $\{0\}$, on the complex vector part and not on the slice. A photon carries both, and they are different elements in different sectors.

### What the Algebra Supplies and What Is Standard

Supplied by the algebra: the two invariants and their independence, the four strata, the spectra, the restriction to the anti-Hermitian space with the dimensions $4$, $1$, $3$ and $0$, the idempotent and unipotent normal forms, and the identity $N-B^{2}=Q_t^{2}$ that turns into the exchange of the slices under multiplication by $i$. Standard physics transcribed: the four-momentum and its mass shell, the light cone, the rest frame, the Bloch ball, the linear entropy and the Gibbs state. Interpretation: reading $N$ as minus a mass squared on one branch and as half the linear entropy on the other, and reading $B^{2}$ as momentum or polarisation, is the framework's structural hypothesis. The masslessness of a momentum and the nullness of a field are inserted conditions, not consequences of the algebra.

### The Zero-Divisor Cone and the Light Cone

**Claim.** The set on which the biquaternion norm vanishes is exactly the set of zero divisors, and on the real material slice that set is the light cone of Minkowski space — so the interval is not imported into the algebra and made to vanish, it *is* the algebra's own quadratic form, and its vanishing is the boundary of invertibility.

- $\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ is a nondegenerate complex quadratic form; its zero set is the complex cone $\mathcal Z$ of complex dimension three with the origin removed, and its elements are exactly the zero divisors.
- The zero divisors split into pure nilpotents ($Q_t=0$, $\vec Q^2=0$) and non-pure multiples of nontrivial idempotents ($Q_t\neq0$, $\tilde Q^2=2Q_t\tilde Q$).
- On the division slices $\mathbb{B}_C$ and $\mathbb{B}_H$ the cone meets only the origin; on $\mathbb{B}_\Phi$ its vanishing locus is the Minkowski light cone; on $\mathbb{B}_\Psi$ it is the corresponding Hermitian cone.
- Every future or past null point of $\mathbb{B}_\Phi$ with $r'_t\neq0$ is a real multiple of an idempotent: $\tilde R_\Phi=2ir'_t\tilde Q_{\mathrm{id}}(-\vec u_x)$.
- The d'Alembertian is the norm of the gradient, $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial_t^2=\Box_\Phi$; a plane wave is dispersionless iff its wavevector is null, and $\Box_\Phi\Xi\sim10^{-8}$ for the three-mode superposition check.
- A rotor congruence preserves the norm and therefore the cone; the cone is intrinsic.
- The same set appears in momentum space (massless shell), field space (null electromagnetic field), wave space (dispersionless waves) and as the boundary of the cone of squares of the Hermitian sector.
- $\tilde Q$ is invertible exactly when $\langle\tilde Q\rangle_{\natural}\neq0$, so the cone is the boundary of the invertible sector; a horizon reading is structural, with the scale imported rather than fixed by the algebra.

| question | answer |
| --- | --- |
| the zero set | $N=0$, exactly the zero divisors |
| the two families | pure nilpotents and idempotent multiples |
| the material slice | the Minkowski light cone |
| the division slices | only the origin |
| the wave operator | $\Box_\Phi=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$ |
| the boundary | cone = boundary of invertibility |

## The Group of Invertibles, the Cone and the Orders

### The Load-Bearing Ideas

#### 1. The criterion, and the three classes

$$
\langle\tilde Q\rangle_{\natural}=\sum_{\imath\in\{t,x,y,z\}}Q_{\imath}^{2},\qquad \tilde Q^{-1}=\frac{\tilde Q^{\natural}}{\langle\tilde Q\rangle_{\natural}},\qquad \mathbb{B}=\mathbb{B}^{\times}\uplus\mathcal N,
$$

with the zero-divisor set the punctured cone $\mathcal N\setminus\{0\}$.

| Condition on $\langle\tilde Q\rangle_{\natural}$ | Condition on $\tilde Q$ | Class |
|---|---|---|
| $\neq0$ | automatically $\neq0$ | N-Regular; an invertible element of $\mathbb{B}^{\times}$ |
| $=0$ | $\tilde Q=0$ | N-Null; the origin, neither invertible nor a zero divisor |
| $=0$ | $\tilde Q\neq0$ | N-Null; a zero divisor, a point of $\mathcal N\setminus\{0\}$ |

An invertible element is a reversible operation: multiplication by it is a bijection with inverse multiplication by its inverse, the norm is the scale of the operation and the norm-one slice $\mathbb{B}^{\times}_{1}=\{\langle\tilde Q\rangle_{\natural}=1\}$ is its shape, a general unit being a complex scale times a norm-one element (two-to-one on the central line). A zero divisor is an operation that forgets: a nonzero $\tilde Q$ with zero norm has a nonzero annihilator $\tilde Q_2$ with $\tilde Q\tilde Q_2=0$ or $\tilde Q_2\tilde Q=0$, and in the matrix model its image has rank one, so it kills a direction. The apex is no operation: the origin is the zero map, which has no inverse, and it is excluded from the zero-divisor set by the convention that both factors of a zero product are nonzero — *the one point of the wall that is not a wall*.

The boundary of the reading: a zero divisor is not "irreversible in time" but non-invertible as a linear map; the algebra has no arrow and no dynamics.

#### 2. The same cone bounds the pure states, and gives a divisibility order

On the informational sector $\mathbb{B}_\Psi$ the unit-weight slice of the positive cone is the Bloch ball, its boundary the pure states, and every pure state is a zero divisor, the pure-state idempotents satisfying $\langle\tilde Q_{\mathrm{id}}\rangle_{\natural}=0$ on the Bloch sphere; so the cone meets the positive cone in the cone over the pure states. The two readings are of one set and not of one physical object: on $\mathbb{B}_\Phi$ the cone is the light cone, on $\mathbb{B}_\Psi$ its unit-weight slice is the state boundary, and the sector cut is what decides which reading applies.

Divisibility: $a$ divides $b$ when $b=ac$; an invertible element divides every element, since $b=u(u^{-1}b)$, and one dividing every element divides $e_t$, hence is invertible; a nonzero element is a zero divisor exactly when it divides $0$ with a nonzero cofactor. So

$$
\text{units}=\{\text{divisors of every element}\},\qquad \mathcal N\setminus\{0\}=\{\text{divisors of }0\},
$$

and the apex divides only $0$ and is divided by everything. The order structure is the divisibility preorder, the invertibles its top class — a preorder, not a total order, carrying no cost, so it gives the shape of a resource theory and not the theory.

The monoid of processes: left multiplication $L_{\tilde Q}$ is injective in $\tilde Q$ and composes by $L_{\tilde Q_1}\circ L_{\tilde Q_2}=L_{\tilde Q_1\tilde Q_2}$, so the left multiplications form a monoid whose units are exactly the off-cone elements and whose non-invertibles are the zero divisors together with zero. Which of the two products is the physical composition is open: associativity is order-blind, the commutator $[\tilde Q_1,\tilde Q_2]$ measures order sensitivity, and the algebra supplies both orders and selects neither.

#### 3. The shape of the reversible region

$\mathbb{B}^{\times}$ is open and dense, connected, of real dimension eight, with $\partial\mathbb{B}^{\times}=\partial\mathcal N=\mathcal N$; under the matrix model it is $GL_2(\mathbb{C})$ and the norm is the determinant:

$$
1\longrightarrow\mathbb{B}^{\times}_{1}\cong SL_2(\mathbb{C})\longrightarrow\mathbb{B}^{\times}\cong GL_2(\mathbb{C})\xrightarrow{\det}\mathbb{C}^{\times}\longrightarrow1,
$$

the centre $\mathbb{C}^{\times}e_t$ of real dimension two, on which the determinant is the squaring map. The polar decomposition gives strong deformation retractions

$$
\mathbb{B}^{\times}\longrightarrow\mathrm{U}(\mathbb{B})\cong\mathrm{U}(2),\qquad \mathbb{B}^{\times}_{1}\longrightarrow S^{3},\qquad \mathbb{B}^{\times}\simeq S^{1}\times S^{3},\qquad \mathbb{B}^{\times}_{1}\simeq S^{3},
$$

with $\pi_1\cong\mathbb{Z}$, $\pi_2=0$, $\pi_3\cong\mathbb{Z}$ and universal cover homotopy equivalent to $\mathbb{R}\times S^{3}$. The kernel of the exponential is not discrete: it meets the diagonal part in the parity-matched lattice $L=\pi im\,e_t+\pi n\vec U$ with $m\equiv n\pmod 2$, but the full kernel also contains continuous families of logarithms, so it is not a covering group and its lattice part is not the fundamental group.

The topology is carried by the compact form: every unit deforms to a $*$-unitary one and every norm-one unit to a unit quaternion, so the boosts and dilations are a contractible thickening and add no loops or components — a deformation, not a physical relaxation. The norm-one slice is the shape of a frame: $\mathbb{B}^{\times}_{1}/\{\pm e_t\}\cong SO_{+}(1,3)$, the proper orthochronous Lorentz group, so a norm-one unit is a spin frame, an algebraic frame and not a laboratory.

The two loops: the complement of the cone in $\mathbb{C}^{4}$ has fundamental group $\mathbb{Z}$ generated by a loop linking the cone, which in the matrix picture is a loop along which the determinant winds once; the central phase circle $Ae_t$ with $\lvert A\rvert=1$ has determinant $A^{2}$ and is therefore twice the generator, not the generator itself; the universal cover replaces the loop direction by a real line. The third homotopy group is generated by the unit quaternions. The fibre of the logarithm is a lattice coset, not $\pi_1$: for an invertible element with $B\neq0$ the logarithms differ by the parity-matched lattice $\pi im\,e_t+\pi n\vec U$ with $\vec U=\vec Q/B$; a loop is a map out of $S^{1}$ while a kernel element is a period of the exponential.

#### 4. The cone and its link

The cone is the zero set of one polynomial, smooth away from its apex, and contractible; its only topological invariant is its link

$$
L=\mathcal N\cap S^{7}_{E},
$$

the intersection with the Euclidean unit sphere: a closed connected real five-manifold, an $S^{1}$-bundle over $\mathbb{P}(\mathcal N)\cong S^{2}\times S^{2}$, nontrivial (first Chern class nonzero, the sum of the two hyperplane classes up to sign), with $L\cong S^{2}\times S^{3}$, $\pi_1(L)=0$ and $\pi_2(L)\cong\mathbb{Z}$. It is not $S^{5}$, so the apex is a genuine singularity of the cone — a wall without holes, the holes living in its link, so the radial extent of the light cone carries no topology and the directions carry it.

The link is the space of complex null directions: a nonzero N-null element is a rank-one matrix $\mathsf{M}_2(\tilde Q)=uv^{\mathsf T}$ with $u=(\alpha,\beta)$, $v=(\gamma,\delta)$, determined up to $(u,v)\mapsto(\alpha u,\alpha^{-1}v)$, so the link is $S^{3}\times S^{3}$ by the circle acting that way — two projective spinors and a relative phase, the two $S^{2}$ factors the two celestial spheres and the $S^{1}$ fibre the little-group phase. On the real material sector the two spinors are conjugate and the pair collapses to one projective spinor, so the link becomes the ordinary $S^{2}$ of null directions. The apex is not a direction: the link of a manifold point is a sphere, the link of the apex is not, so the zero four-vector is neither a direction nor a state; the singularity is topological, not curvature.

#### 5. The orders: the discrete skeleton of the real sector

An order is a subring that is a free abelian group of rank four and whose $\mathbb{Q}$-span is the algebra:

$$
\mathcal L=\mathbb{Z}e_t\oplus\mathbb{Z}\vec e_x\oplus\mathbb{Z}\vec e_y\oplus\mathbb{Z}\vec e_z,\qquad \mathcal L_{\mathrm H}=\mathcal L\oplus\mathbb{Z}\omega,\qquad \omega=\tfrac12(e_t+\vec e_x+\vec e_y+\vec e_z),
$$

the Lipschitz order and the Hurwitz order, the second containing the first with index two and maximal. Their groups of invertibles are finite:

$$
\mathcal L^{\times}\cong Q_8,\qquad (\mathcal L_{\mathrm H})^{\times}\cong 2T,
$$

the quaternion group of order eight and the binary tetrahedral group of order twenty-four — unit-group index three although the lattice index is two. The finite subgroups of $Sp(1)=S^{3}$ are the cyclic groups, the binary dihedral groups and the binary polyhedral groups $2T$, $2O$, $2I$ of orders $24$, $48$, $120$; the twenty-four Hurwitz units are the vertices of the N-regular $24$-cell in $\mathbb{B}_H\cong\mathbb{R}^{4}$, whose symmetry group is the Weyl group $F_4$ of order $1152$, containing $B_4$ of order $384$, both strictly larger than the group of invertibles — the figure has more symmetries than the units supply. The twenty-four units give twelve distinct rotations $\tilde Q_1\mapsto v\tilde Q_1v^{*}$ of the real slice, with $2T/\{\pm e_t\}\cong A_4$, and the five families of finite subgroups are the five simply laced Dynkin types, the McKay correspondence.

The finite group has no phase: it is discrete and lies in the real slice, while the continuous phase comes from the centre $\mathbb{C}^{\times}e_t$ — a finite symmetry has no clock. The Hurwitz units are the tetrahedral half of the Clifford lift: $2O$ of order $48$ lifts the one-qubit Clifford group (projective image the octahedral group of order $24$), and $2T$ of order $24$ is its index-two half, so the identification of the Hurwitz units with the single-qubit Clifford group is wrong by the index two. The complex order sees the light cone: the integral biquaternions $\mathbb{Z}[i]\otimes_{\mathbb{Z}}\mathcal L_{\mathrm H}$ have an infinite group of invertibles, since a pure N-null element with Gaussian-integer coefficients such as $P=\vec e_x+i\vec e_y$ ($P^{2}=0$) generates $(e_t+P)^{n}=e_t+nP$ with $\langle e_t+P\rangle_{\natural}=1$ for $n\in\mathbb{Z}$ — the real orders have finite groups because the real sector is definite and has no null direction.

## What the Article Does Not Claim

### What the Article Does Not Claim: The Partition and the Four Regimes

- The partition is complete and is not a classification up to equivalence: the four regimes are sets, and two elements of one regime can be inequivalent in every other respect; the partition answers two questions and no more.
- A regime is not a phase: no order parameter, no free energy, no continuity — two regimes of different dimension cannot be connected by a path staying inside their union.
- The names do not extend over the complex algebra: *rest frame*, *light ray*, *vacuum* name what the material slice reaches; the non-scalar part and the nilpotent ladder are not matter.
- Independence is a statement about gradients, not causes: the invariants are functionally independent off the square-zero set, not statistically independent, and nothing says a process can change one without the other.
- The product law is not a composition law for regimes: a product of two elements of a regime can lie in another, and two N-null elements can multiply to zero; the partition is not a congruence of the multiplicative structure.
- The type of the unipotent product is an interval of the complex pairing, not a statement about real light rays, since the material slice has no non-zero nilpotent.
- The two operator loci are loci of linear maps; no norm or rank here is a probability and no index is a charge.

### What the Article Does Not Claim: The Group of Invertibles, the Cone and the Orders

- The partition is algebraic, not temporal: no arrow, no dynamics, and the physical arrow requires a process and a law.
- The two readings of the cone are not unified by the algebra: it is a light cone only after the material sector is cut out and a state boundary only after the unit-weight slice is taken.
- The horizon reading — where a process loses information — supplies the common set, not the thermodynamics; the area law, temperature and second law belong elsewhere, and the cone is a horizon in the sense of a boundary at which the map stops being reversible, not a metric horizon with a temperature.
- No resource theory in the strict sense is constructed: the algebra supplies a preorder and a composition, not a complete set of monotones.
- Which product is the physical composition is open; a composition law is not a dynamics.
- The orders are arithmetic: no lattice spacing, no dynamics, no spectrum; the infinite unit family $e_t+kP$ is not a spacetime translation, since it is invertible in the complex order and is not an element of the material sector.
- The winding is a property of the group, not a quantisation of a physical charge; the algebra does not say that the phase is compact in nature.
- The retraction is a deformation, not a physical relaxation.
- The McKay classification exhibits no orbifold of the algebra and no action of the finite groups on the fields.

## Five-Sentence Summary

### Five-Sentence Summary: The Partition and the Four Regimes

1. The two predicates $N\neq0$ and $B^{2}\neq0$ give four regimes, because the characteristic polynomial has $N$ as constant term and $-4B^{2}$ as discriminant, so its four degeneration patterns are mass in motion, the rest frame and exceptional point, the light ray, and the vacuum with its nilpotent ladder.
2. Neither cone contains the other — $e_t+i\vec e_x$ is null with two modes, $e_t+\vec e_x+i\vec e_y$ invertible with none — and the gradients show functional independence except on $Q_t=0$ and the scalar line.
3. The two walls meet exactly on the square-zero elements and are tangent there away from the origin, so no first-order measurement separates a change of mass from a change of splitting.
4. Three invariants give two, four and six types, the two decompositions fail in opposite mixed regimes, and the sandwich is singular exactly on the norm cone while the derivation is nilpotent exactly on the discriminant cone.
5. A product of two unipotents has $Q_t=1-s$ and $B^{2}=s(2-s)$, elliptic for $0<s<2$ and hyperbolic outside, and the norm-one group is generated by such products except at the full turn $-e_t$.

### Five-Sentence Summary: The Two Indefinite Slices, Dimensions, Mass and Purity

1. The partition restricted to the material slice has four cells of real dimensions $4$, $3$, $1$ and $0$.
2. The first predicate is invertibility; the second is the presence of a direction, which is momentum on matter and polarisation on states.
3. The mass is the modulus of the norm on the timelike branch only, and the spacelike branch is in the same cell.
4. The photon's momentum is the three-dimensional stratum $\Sigma_{01}$, whose apex is the zero momentum.
5. On the state slice the same norm is half the linear entropy, so three of the cells are the interior, the boundary and the centre of the Bloch ball and the fourth lies outside the normalization.

### Five-Sentence Summary: The Group of Invertibles, the Cone and the Orders

1. The algebra splits into the invertibles $\{\langle\tilde Q\rangle_{\natural}\neq0\}$ and the zero-divisor cone, with the origin the only element of neither class, and the split reads as reversible versus forgetful operations, as the boundary of the pure states on the informational sector, and as the divisibility preorder.
2. The group is open, dense, connected, of real dimension eight, isomorphic to $GL_2(\mathbb{C})$, retracting onto $\mathrm{U}(2)$ so that it is homotopy equivalent to $S^{1}\times S^{3}$ with $\pi_1\cong\mathbb{Z}$, $\pi_2=0$, $\pi_3\cong\mathbb{Z}$, its norm-one slice modulo the central sign being $SO_{+}(1,3)$.
3. The fundamental group is generated by a loop linking the cone, the central phase circle being twice that generator, and the parity-matched lattice of logarithm periods is a fibre of the exponential and not the fundamental group.
4. The cone is contractible, smooth off its apex, and its link is an $S^{1}$-bundle over $S^{2}\times S^{2}$ homeomorphic to $S^{2}\times S^{3}$ with $\pi_1=0$ and $\pi_2\cong\mathbb{Z}$ — not $S^{5}$, hence the apex is a genuine singularity.
5. The orders are the Lipschitz and Hurwitz lattices with groups of invertibles $Q_8$ and $2T$, the twenty-four Hurwitz units being the vertices of the $24$-cell whose $F_4$ symmetry group of order $1152$ is far larger than the units, and the complex order has an infinite group of invertibles because it contains a null direction.

## One-Sentence Version

### One-Sentence Version: The Partition and the Four Regimes

Two quadratic conditions, invertibility and distinct eigenvalues, cut the algebra into four kinematic regimes whose walls are tangent on the square-zero set, and the whole structure is the four degeneration patterns of one quadratic.

### One-Sentence Version: The Two Indefinite Slices, Dimensions, Mass and Purity

The four strata of the partition, restricted to an indefinite slice, are four cells of dimensions $4$, $3$, $1$ and $0$, read as mass and motion on matter and as mixedness and purity on states.

### One-Sentence Version: The Group of Invertibles, the Cone and the Orders

Invertibility is reversibility, the zero-divisor cone is the wall where a map forgets a direction and its contractible body carries only a nontrivial link, and the orders are the finite arithmetic skeletons of the real sector.

## What This Simplification Omits

### What This Simplification Omits: The Partition and the Four Regimes

- The four-regime table's dimension column and proofs, the readings I.10.a to I.10.l, the Summary of Notation and Further Reading, and the four-regime section's prose per regime (only the distinguishing sentences are kept).

Kept: the four regime definitions with cone notation; the four-regime table with spectra and names; both independence witnesses with their spectra and minimal polynomial; both gradients with the rank statement; the square-zero identification with the $\tilde Q^{2}$ identity and the two-direction argument; the tangency and its first-order reading; the chain table with the three forgetting statements and the two splits; the two-decomposition table with the opposite-failure reading; the three operators with their loci and ranks; the unipotent product with $s$, the interval, the endpoint defect, the sign warning, both worked cases, and the image theorem with the $s=2$ exception; the material-slice readings with the emptiness of the non-scalar part and the nilpotent ladder; and the two idempotent and nilpotent strata of the zero-divisor cone with the null-field reading.

### What This Simplification Omits: The Two Indefinite Slices, Dimensions, Mass and Purity

- The proofs of the four intersections; the dimension argument in full; the thermal path through the three cells; the twelve interpretations with their boundaries; the photon's spin and helicity, which are outside the stratum; the notation table and further reading.

Kept: the claim; the symbols; the two invariants and their identity; the mechanism of the dimension drop; the four strata with their spectra; the mass-branch correction; the state slice and $S_{\mathrm{lin}}=2N$; the exchange by $i$; the separation of null momentum from null field; the zero-divisor cone, the light cone on the material slice and the horizon reading.

### What This Simplification Omits: The Group of Invertibles, the Cone and the Orders

- The three pairings' domains table and its witnesses, the section on which composition is physical, the readings' boundaries in full, the Summary of Notation and Further Reading.

Kept: the criterion, the inverse formula and the three-class table; the reversible-operation, zero-divisor and apex readings with the temporal caveat; the Bloch-ball reading and the sector warning; the divisibility characterisation with the apex's position; the monoid, the order-sensitivity and the open question of composition; the openness, density, connectedness, dimension, the determinant sequence, the centre and the squaring map; the retraction, the homotopy equivalence, all four homotopy statements, the universal cover, the non-discrete kernel with the parity-matched lattice and the frame identification; the two loops, the determinant-$A^{2}$ double winding, the universal cover picture, the $\pi_3$ generator and the log-fibre distinction; the cone's contractibility, the link's bundle, its nontriviality, its homeomorphism type, its two homotopy groups, the not-$S^{5}$ conclusion and the spinor parametrisation with its material collapse; the apex discussion; both orders with $\omega$, the index, the maximality, $Q_8$ and $2T$, the unit-group index three, the finite subgroup list with orders $24,48,120$, the $24$-cell with $1152$ and $384$, the twelve rotations, $A_4$, McKay, the no-phase remark, the Clifford index-two correction, and the infinite complex-order family.

## Situation in Case of a Particular Spatial Direction

### Situation in Case of a Particular Spatial Direction: The Partition and the Four Regimes

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the partition's two invariants, and the projection read is the regime.

#### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

#### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

### Situation in Case of a Particular Spatial Direction: The Two Indefinite Slices, Dimensions, Mass and Purity

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the direction of a null momentum, and the projection read is the stratum. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the momentum is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to the energy, and the stratum is the same for both signs of the ray, because a ray and its opposite are two lines in one stratum. The identity is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

#### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

#### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

### Situation in Case of a Particular Spatial Direction: The Group of Invertibles, the Cone and the Orders

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the cone's own generator, which is null, and the projection read is the order. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the generator is the ray $\tilde{\mathcal L}_{\Phi,\mp}$ up to scale, and the order is the arithmetic that contains it: the complex order contains such an N-null element and its group of invertibles is infinite, while a real order contains no null direction and its group is finite. The identity is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

#### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

#### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
