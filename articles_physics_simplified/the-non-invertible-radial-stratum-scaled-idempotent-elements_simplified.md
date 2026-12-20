# __The Non-Invertible Radial Stratum: Scaled Idempotent Elements (simplified)__

----> <a href="../articles_physics/the-non-invertible-radial-stratum-scaled-idempotent-elements.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On the stratum $\Sigma_{01}=\{N=0,\ B^{2}\neq0\}$ — the null cone minus the spectral cone — masslessness is a failure of the *magnitude* and not of the spectrum: the element is a zero divisor with no inverse, no logarithm and no polar decomposition, and it still has two distinct eigenvalues, a unique eigenbasis and a linear set of powers.

**The potency name.** The stratum is the **scaled idempotent** class: $\tilde Q/(2Q_t)$ is an idempotent, and the scale is $2Q_t$.

**Conventions.** *Invertible* means $N=\langle\tilde Q\rangle_{\natural}\neq0$ and *non-invertible* means $N=0$; *radial* means $B^2=Q_x^2+Q_y^2+Q_z^2\neq0$ and *non-radial* means $B^2=0$.

## The Load-Bearing Ideas

### 1. One predicate decides the other

Here $N=Q_t^{2}+B^{2}$ (the norm) vanishes and $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ (the vector square) does not, and the two answers are opposite. On the null cone the first predicate in fact decides the second: $N=0\Rightarrow B^{2}=-Q_t^{2}$, so on $\mathcal N$ one has $B^{2}\neq0\iff Q_t\neq0$. The eigenvalue sum is $2Q_t$ and the eigenvalue product is $N=0$, so one number does both jobs — the non-zero scalar part keeps the two eigenvalues apart and puts the product on the cone; were $Q_t$ zero both would vanish and the spectrum would be $\{0\}$. In the discriminant, $\Delta_\Phi=4Q_t^{2}-4N=4Q_t^{2}\neq0$: the stratum is the locus of vanishing norm and non-vanishing discriminant, which in the $2\times2$ images reads *determinant zero and discriminant not* — the exact opposite of the previous stratum. The two gradients $\vec\nabla_\Phi N=2(Q_t,\vec Q)$ and $\vec\nabla_\Phi B^{2}=2(0,\vec Q)$ are proportional only if $Q_t=0$ or $\vec Q=0$, neither of which holds here, so the null cone and the spectral cone cross transversally along the whole stratum and the doubly degenerate stratum is nowhere dense in the null cone there.

The stratum is $\mathcal N\setminus\mathcal S$ with $\mathcal N=\Sigma_{01}\sqcup\Sigma_{00}$, of complex dimension three and real dimension six — the same as the spectral stratum and one less than the open stratum in each count — Zariski-open and dense in the null cone, smooth, connected, and a cone with its apex removed; its boundary inside the cone is exactly the locus on which its own parametrisation fails, the nilpotent directions. Over sixty random null elements built as $Q_t(e_t+\vec\zeta)$ with $\vec\zeta^{2}=e_t$, the norm vanished to $5.2\times10^{-14}$ and the idempotent below satisfied $\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}$ to $2.0\times10^{-15}$.

### 2. Five descriptions of one condition

| description | statement | what it fixes |
| --- | --- | --- |
| predicate | $N=0$, $B^{2}\neq0$ | the two invariants |
| cone difference | $\mathcal N\setminus\mathcal S$ | the position among the strata |
| scalar part | $Q_t\neq0$ on $\mathcal N$ | the eigenvalue sum, half of it |
| idempotent form | $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}\neq0,e_t$ | the direction and the scale |
| spectrum | $\{\digamma_{\mathrm{scl}},0\}$, $\digamma_{\mathrm{scl}}\neq0$ | the spectral type |

The descriptions are equivalent and each names a different datum; the pair $(\digamma_{\mathrm{scl}},\tilde\Pi_{\mathrm{id}})$ is determined by the element and the element by the pair, so the correspondence is a bijection and not a parametrisation with a kernel — there is no redundancy in the decomposition of a null element. An element of the stratum is a scaled projector, and the projection is *primitive*: not a sum of two non-zero orthogonal idempotents. Everything that survives below is a consequence of primitivity, and everything that fails is a consequence of the scale being the scale of a null object.

### 3. The element is a scale times a direction, and the direction is a root of $+1$

$$
\tilde Q=\digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}},\qquad \digamma_{\mathrm{scl}}=2Q_t,\qquad \tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t}=\frac12\bigl(e_t+\vec\zeta\bigr),\qquad \vec\zeta=\frac{\vec Q}{Q_t},\qquad \vec\zeta^{2}=e_t ,
$$

the identity $\tilde Q^{2}=(Q_t^{2}-B^{2})e_t+2Q_t\vec Q$ becoming $\tilde Q^{2}=2Q_t\tilde Q$ after $B^{2}=-Q_t^{2}$, and division by $4Q_t^{2}$ giving idempotence. The idempotent has $\operatorname{Sc}\tilde\Pi_{\mathrm{id}}=\tfrac12$, $N(\tilde\Pi_{\mathrm{id}})=0$ and $B^{2}(\tilde\Pi_{\mathrm{id}})=-\tfrac14$ — trace one and determinant zero in the matrix model.

The direction is a root of $+1$ and *not* an isotropic vector: $\vec\zeta$ has $\zeta_x^{2}+\zeta_y^{2}+\zeta_z^{2}=-1$, so its vector square is $-1$ and not zero — the opposite of the previous stratum, where the vector part was isotropic and the scalar part arbitrary. The two mixed strata divide the null directions of the algebra between them: one carries the isotropic vectors, the other the roots of $+1$.

Each null line contains exactly one idempotent, because $(\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}})^{2}=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ reduces to $\digamma_{\mathrm{scl}}^{2}=\digamma_{\mathrm{scl}}$, whose solutions are $0$ and $1$; computed, $\digamma_{\mathrm{scl}}=2$ misses idempotence by $1.55$ and $\digamma_{\mathrm{scl}}=i$ by $1.10$. So the stratum carries a *canonical* section of its own projectivisation, $[\tilde Q]\mapsto\tilde Q/(2Q_t)$ — canonical because $Q_t$ is determined by the element and not chosen: the trace normalises what the modulus cannot.

Geometrically the stratum is a $\mathbb{C}^{\times}$-bundle over the primitive idempotents, a smooth affine quadric with two points removed — the quadric $\zeta_x^{2}+\zeta_y^{2}+\zeta_z^{2}=-1$ of complex dimension two, minus the two central roots $\vec\zeta=\pm e_t$, which give $\tilde\Pi_{\mathrm{id}}=e_t$ and $0$; after removing them and multiplying by $\mathbb{C}^{\times}$ the count is $2+1=3$ complex and $4+2=6$ real. The base is the complexified celestial sphere: the Hermitian idempotents are $\vec\zeta=i\vec n$ with $\vec n\in S^{2}$, a two-sphere inside the quadric since $(i\vec n)^{2}=e_t$ for every real unit $\vec n$. The stratum is connected and homogeneous, a single orbit of $\mathbb{C}^{\times}\times\mathbb{B}^{\times}$ acting by scaling and inner automorphisms, so no element is distinguished from another except by the value of $\digamma_{\mathrm{scl}}$, which is fixed by the element; and it lies on the boundary of the group of invertibles, being what a massive element becomes when its mass goes to zero without its momentum going to zero.

### 4. What survives: the spectral description in full

The spectrum is $\{\digamma_{\mathrm{scl}},0\}$ with distinct roots, so every spectral object exists and is unique:

$$
p_{\tilde Q}(X)=X(X-\digamma_{\mathrm{scl}}),\qquad e_{+}=\tilde\Pi_{\mathrm{id}},\qquad e_{-}=e_t-\tilde\Pi_{\mathrm{id}},\qquad \tilde Q=\digamma_{\mathrm{scl}}\,e_{+}+0\cdot e_{-}.
$$

Both spectral idempotents are in the stratum and are orthogonal, so the identity decomposes into two null idempotents, $e_t=\tilde\Pi_{\mathrm{id}}+\tilde\Pi_{\mathrm{id}}'$ with $N=1$ and $N(\tilde\Pi_{\mathrm{id}})=N(\tilde\Pi_{\mathrm{id}}')=0$. The powers are linear in the element,

$$
\tilde Q^{n}=\digamma_{\mathrm{scl}}^{\,n-1}\tilde Q,\qquad n\geq1,
$$

checked at $\digamma_{\mathrm{scl}}^{6}$ for $n=7$ to $1.9\times10^{-10}$ and at $n=2$ to $8.9\times10^{-15}$; there is a unique corner form $\operatorname{diag}(\digamma_{\mathrm{scl}},0)$, four joint eigenvectors, and a four-idempotent centraliser. A zero eigenvalue is *a value*, not a missing mode: it is one eigenvalue of one element, with its own idempotent and its own line in both annihilators, and a count of eigenvalues is a count of spectral data, not of particles.

### 5. What fails: the polar description in full

The modulus is zero and the unit factor diverges, $\varrho e^{i\theta_{\mathrm{pha}}}=\sqrt N=0$, so $\tilde Q/(\varrho e^{i\theta_{\mathrm{pha}}})$ and $N(\tilde Q^{-1})$ are undefined. There is no inverse and no logarithm:

$$
N(\tilde Q\tilde X)=0\ \text{for every }\tilde X,\qquad N\bigl(e^{X}\bigr)=e^{2X_t}\neq0\ \text{for every }X,
$$

the second checked over thirty random $X$ to $3.4\times10^{-13}$ — the image of the exponential misses the null cone entirely, so no logarithm reaches the stratum, which says that the stratum contains no one-parameter subgroup but *not* that the element has no flow. The flow leaves the cone and never returns:

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\bigl(\cos(\theta B)e_t+\sin(\theta B)\vec U\bigr),\qquad N\bigl(e^{\theta\tilde Q}\bigr)=e^{2\theta Q_t}\neq0,
$$

with $\vec U=\vec Q/B$ and $\vec U^{2}=e_t$; at $\theta=0.3$, $1$, $2$ the gap between computed norm and $e^{2\theta Q_t}$ was $2.5\times10^{-16}$, $7.1\times10^{-16}$ and $7.2\times10^{-15}$. So the two mixed strata fail in opposite descriptions: the previous one keeps the modulus and loses the eigenbasis, this one keeps the eigenbasis and loses the modulus.

### 6. Two operators, two kernels, one frozen mode

Both multiplications are $\digamma_{\mathrm{scl}}$ times a projection:

$$
L_{\tilde Q}^{2}=\digamma_{\mathrm{scl}} L_{\tilde Q},\qquad R_{\tilde Q}^{2}=\digamma_{\mathrm{scl}} R_{\tilde Q},\qquad \operatorname{rank}L_{\tilde Q}=\operatorname{rank}R_{\tilde Q}=2,\qquad \dim\ker L_{\tilde Q}=\dim\ker R_{\tilde Q}=2,
$$

and the two kernels are *different* planes meeting in one line:

$$
\ker L_{\tilde Q}=\mathbb{C}\vec\Pi_{\mathrm{nil},+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}',\qquad \ker R_{\tilde Q}=\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}',\qquad \ker L_{\tilde Q}\cap\ker R_{\tilde Q}=\mathbb{C}\tilde\Pi_{\mathrm{id}}' ;
$$

in the idempotent basis $L_{\tilde Q}/\digamma_{\mathrm{scl}}=\operatorname{diag}(1,1,0,0)$ and $R_{\tilde Q}/\digamma_{\mathrm{scl}}=\operatorname{diag}(1,0,1,0)$. Computed, both ranks are two, the two kernels sum to a three-dimensional space and meet in a line. The element annihilates information, and the two one-sided readings annihilate *different* information; the shared line is the frozen mode.

### 7. The material part: the light cone minus its apex

The material case is *the massless regime*.

On the material slice the norm is the interval and the vector square the momentum squared, so the stratum is one real equation and one inequality,

$$
\Sigma_{01}\cap\mathbb{B}_\Phi=\Bigl\{iE\bigl(e_t+\vec n\bigr):\ E\neq0,\ \lvert\vec n\rvert=1\Bigr\},
$$

a cone of real dimension three inside a stratum of real dimension six — one dimension for the energy and two for the direction, with the apex $\vec p=0$, $E=0$ excluded and belonging to the doubly degenerate stratum. A momentum costs one real equation because its norm is real on the material slice; a general element costs two, because its norm is complex, so nullness of a momentum is one condition inside the stratum and nullness of a field is the intersection of two. The idempotent is the Hermitian projector along the direction, $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t-i\vec n)$ with $\tilde\Pi_{\mathrm{id}}^{*}=\tilde\Pi_{\mathrm{id}}$, so the material idempotents are a two-sphere inside the complex quadric: the celestial sphere of the momentum.

The momentum is one spinor times its conjugate: in the matrix model the null momentum is rank one and anti-Hermitian, so $-i\tilde P_\Phi$ is positive rank one and factors as

$$
\tilde P_\Phi=i\,\zeta\zeta^{\dagger},\qquad \zeta\in\mathbb{C}^{2},\qquad \zeta^{\dagger}\zeta=2E,
$$

checked to $3\times10^{-15}$ on null momenta of three energies. Here $\zeta$ is a two-component column, not the root of $+1$ written $\vec\zeta$ above; the cone sees $\zeta$ only through $\zeta\zeta^{\dagger}$, since the phase rotation $\zeta\mapsto e^{i\xi_{\mathrm{pot}}}\zeta$ leaves $\tilde P_\Phi$ unchanged — so the cone holds the ray of the spinor and not its phase. That is why the cone derives no spin: a helicity is the weight of a phase under the little group, and the phase is exactly what $\tilde P_\Phi$ does not see. The two frequencies are $2iE$ and $0$, and their ratio is $e^{-2\theta_{\mathrm{rap}}}$: at $\vec p=0$ the ratio is one and the two moduli coincide at $m$, at $\lvert\vec p\rvert=E$ it is zero and the smaller one is gone — the rank drop is the limit of a ratio the boost sets, not a separate condition.

A light ray in this sense has a direction, an energy and a phase; it has no rest frame, no inverse and no generator; it is not a trajectory and not a world line, but one null element with its projector, its spectrum and its two annihilators.

The sum of two null momenta is massive unless they are parallel:

$$
N(\tilde P_1+\tilde P_2)=-2E_1E_2(1-\cos\theta),\qquad m^{2}=2E_1E_2(1-\cos\theta),
$$

checked over one hundred random pairs to $7.1\times10^{-15}$. Mass is not additive: it is carried by the failure of the addition to stay on the cone, and it is a function of the angle and of nothing else.


### 8. Three descriptions of one cone

| description | what it is | structure |
|---|---|---|
| complex | $\{\tilde X\in\mathbb{C}^{4}:N(\tilde X)=0\}$ | a quadric, complex dimension three, smooth away from its vertex, irreducible |
| real | the Hermitian slice $Q_t=q_t$, $Q_j=iq_j$, $N=q_t^{2}-(q_x^{2}+q_y^{2}+q_z^{2})$ | the light cone, real dimension three, two components once the vertex is removed |
| projected | the cone's rays | the Klein quadric $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$ over $\mathbb{C}$, the two-sphere over $\mathbb{R}$ |

The form $N$ ($\langle\tilde X\rangle_{\natural}$, the norm) is complex-bilinear, symmetric, non-degenerate and of rank four, and the cone is its zero set. The real slice where the norm is an interval is the Hermitian one, with inertia $(1,3)$ — that is the informational form of a four-vector, real time coefficient; multiplying by $i$ gives the material form $\tilde P_\Phi=i\tilde P$, anti-Hermitian, and the multiplication flips the sign of the norm,

$$
N(i\tilde P)=-N(\tilde P)=-E^{2}+\lvert\vec p\rvert^{2}.
$$

The two forms have the same zero set, so the real light cone is common to both: three-dimensional, and with the vertex removed it has two components, the future and the past cones. Why the descriptions differ: the complex cone is one connected quadric, while the real cone splits into two halves because the real form is indefinite — the one minus is $i^{2}=-1$ on the time slot — and it is the *sign of the time component* that separates them. That sign is what "future" and "past" mean, and it is lost in the complexification.

### 9. A null direction is a spinor up to a phase

Two null vectors that differ by a positive real factor have the same direction, so a direction is an equivalence class, and the class is what the sky is made of; the vector has no scale any observation can fix, only a direction and an overall factor.

A null element has rank-one matrix, so it factors as $\mathsf M_2(\tilde X)=\xi\,\upsilon_{\mathrm{spr}}^{\mathsf T}$ with $\xi,\upsilon_{\mathrm{spr}}\in\mathbb{C}^{2}$, and for a Hermitian null element the two spinors are conjugate,

$$
\mathsf M_2(\tilde X)=\operatorname{tr}\mathsf M_2(\tilde X)\,\xi\,\xi^{\dagger},
$$

with $\xi$ determined up to the phase $e^{i\alpha}$ and the trace a real scale; the factorisation is exact numerically, and multiplying $\xi$ by a phase leaves the outer product unchanged. The phase is not observable in the null direction, which is why a direction is a point of the *projective* spinor space and not of the spinor space — but the phase is observable in interference, and it is the same phase the two-to-one cover of the group acts on. So the null direction's "sign" and the group's two-fold cover are one phenomenon in two costumes. For the real cone the future null directions form a two-sphere,

$$
\{\text{future null directions}\}\cong S^{2}\cong\mathbb{CP}^{1},
$$

the isomorphism being the factorisation: a point of $\mathbb{CP}^{1}$ is a spinor up to phase, and the map to the direction is the outer product.

### 10. The projectivisation, and the real sky inside it

Projectivising the complex cone gives the Klein quadric,

$$
\{\tilde X\in\mathbb{CP}^{3}:N(\tilde X)=0\}\cong\mathbb{CP}^{1}\times\mathbb{CP}^{1},
$$

and the two factors are the two spinor chiralities — a complex null direction is a pair of projective spinors, one of each value, the same two-factor structure the algebra shows in its two commuting complex triples and in the self-dual/anti-self-dual split of the field strength. For the real cone only one factor survives as a real sphere, and the real sky sits inside the Klein quadric as the set of *conjugate pairs*: a null direction is real precisely when its two spinors are conjugate, so the real points are the fixed set of the conjugation that exchanges the two factors.

### 11. The cone is the boundary of the mass shell

The mass shell of mass $m$ is the hyperboloid $N=m^{2}$ in the Hermitian representative and $N=-m^{2}$ in the material one — the sign is the representative's and the cone is common to both. Its boundary in the projectivised momentum space is the null cone: as $m\to0$ the hyperboloid approaches the cone and the projectivised hyperboloid approaches the sky, so the sky is the boundary of every mass shell.

A boost of rapidity $\theta_{\mathrm{rap}}$ acting on a mass $m$ takes it to $(m\cosh\theta_{\mathrm{rap}},m\sinh\theta_{\mathrm{rap}})$ in the time and boost directions; as $\theta_{\mathrm{rap}}\to\infty$ with $m$ fixed both components grow without bound and their ratio tends to one, so the momentum becomes null — the cone is reached at *infinite rapidity*, and it is a limit and not a value.

The stabiliser changes in that limit. For $m>0$ it is $SU(2)$, the rotations about the momentum; for $m=0$ it is $E(2)$, the Euclidean group of the plane — the rotations *and* the two null rotations that shear the momentum. So the little group *grows*, and that growth is why the massless labels are not a limit of the massive ones in the naive sense: the compact part survives, and the two extra generators leave the null momentum fixed without being rotations.

### 12. Why the massless labels are not a term-by-term limit

The massive labels are two numbers — the mass, continuous, and the spin, a half-integer; the massless labels are the helicity, a half-integer, and a continuous parameter the little group's non-compact part carries. The massive module of spin $j$ does not converge to a single massless module as $m\to0$: it splits, the $2j+1$ states falling into helicity multiplets, and the multiplicities diverge as the mass goes to zero because the little group has grown — the limit exists only after a reorganisation. The label space also *folds*: the two Casimirs $N=-m^{2}$ and the Pauli–Lubanski scalar are independent for $m>0$ and become dependent on the cone, where $N=0$ makes the Pauli–Lubanski vector proportional to the momentum, with the helicity as the constant — so the massless label set is not the $m\to0$ limit of the massive one.

On the cone the two values of the fermion carrier stop talking to each other: $W_{\imath}=hP_{\imath}$ (the Pauli–Lubanski vector proportional to the momentum, $h$ the helicity), so the helicity is Lorentz invariant; and because both chiral projectors reduce to the helicity projectors, chirality and helicity coincide. A mass term is the only term in the Dirac equation that couples the two halves, so at $m=0$ the pair $(\tfrac12,0)\oplus(0,\tfrac12)$ degenerates into two independent carriers, one per helicity — which is why the massless fermion's two helicities may be described by separate Weyl fields and the massive one's may not. The coupling that would have to be removed is exactly the mass.

### 13. The conformal group, and what is *not* claimed

The Lorentz group acts on the sky by Möbius transformations,

$$
\xi\mapsto\frac{a\xi+b}{\xi+d},\qquad \begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL_2(\mathbb{C}),
$$

so the group of the sky is $SL_2(\mathbb{C})$ on $\mathbb{CP}^{1}$ — the same $SL_2(\mathbb{C})$ the block has been studying as the group of unit-norm elements of the biquaternion algebra. The Möbius action is two-to-one from $SL_2(\mathbb{C})$ to its projective version, so the sky's conformal group is *smaller* than the biquaternion group by the centre, the biquaternion group's extra element being the sign: the double cover is invisible on the sky and visible in interference.

What is *not* claimed is that the biquaternion group is the four-dimensional conformal group. That group is larger than the Lorentz group — it adds dilations and special conformal transformations — and it is not the biquaternion group and is not contained in it. What the biquaternion group supplies is the Lorentz part and the sky's Möbius action; the rest is an extension. The true claim is that $SL_2(\mathbb{C})$ acts conformally on the sky and that the sky is the boundary of compactified Minkowski space; the false one is that the algebra's group *is* the four-dimensional conformal group.

## The Two Halves of the Stratum

**Hermitian ($\mathbb{B}_{\Psi}$).** $\tilde Q=q_t(e_t+i\vec u)$ with $q_t\neq0$, $|\vec u|=1$: a non-zero real multiple of the Hermitian idempotent $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec u)$. Spectrum $\{2q_t,0\}$, $N=0$, $B^2=-q_t^2\neq0$. Informational reading: the pure state, with the scale $2q_t$ as its weight.

**Anti-Hermitian ($\mathbb{B}_{\Phi}$).** $\tilde Q=q_t(i e_t-\vec u)$: the $i$-image, with $B^2=|\vec q|^2>0$.

Multiplication by $i$ swaps the halves and preserves the stratum: $N(i\tilde Q)=-N(\tilde Q)$, $B^2(i\tilde Q)=-B^2(\tilde Q)$.

**The two slices.** The material slice is the anti-Hermitian half read as the light cone; the informational slice is the Hermitian projector.

## What the Article Does Not Claim

- The zero divisor is not a division by zero: it is a non-invertible element, and the algebra supplies the kernel, the image and the annihilators, not a singularity or an infinity.
- The zero eigenvalue is not an empty mode and not a second particle.
- The absence of a logarithm is a statement about the exponential's image, not about the flow's existence.
- The idempotent is a state only after a choice of form: over the complex algebra a primitive idempotent need not be Hermitian, and then it is a null flag.
- The cone derives no spin, and the mass formula is not a claim about composing physical systems.
- No dynamics is supplied: no evolution equation and no rate; the numerical checks are checks of identities.

- The biquaternion group is not the four-dimensional conformal group, and the conformal group is not contained in it.
- The null cone is not reached at finite rapidity: it is a limit, not a value.
- The massless representations are not the term-by-term limit of the massive ones; the limit exists only after a reorganisation.
- The phase of a null spinor is not observable in the direction, only in interference.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},\pm}^{2}=0$ and $\vec\Pi_{\mathrm{nil},\pm}\vec\Pi_{\mathrm{nil},\mp}=\tilde\Pi_{\mathrm{id},\pm}$, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ is the sum of the two products; they cut the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. On the null cone the norm's vanishing forces $B^{2}=-Q_t^{2}$, so a non-zero scalar part is exactly what keeps the two eigenvalues distinct and the stratum transversal to the spectral cone.
2. Every element is a non-zero multiple of a primitive idempotent, $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}=2Q_t$, and since each null line holds exactly one idempotent, the trace supplies the normalisation the modulus cannot.
3. The spectral description survives entire — distinct eigenvalues $\{\digamma_{\mathrm{scl}},0\}$, two orthogonal null idempotents summing to the identity, and powers linear in the element.
4. The polar description fails entire — zero modulus, no inverse, no logarithm, and a flow that leaves the cone at once as $e^{2\theta Q_t}$.
5. The two one-sided operators are rank-two projections with different kernels meeting in one frozen line, and on the material slice the stratum is the light cone minus its apex, where two null momenta sum to a mass $m^{2}=2E_1E_2(1-\cos\theta)$ belonging to neither.

## One-Sentence Version

The massless stratum is where an element loses its magnitude but keeps its spectrum, so that it can be normalised only by its trace and only its direction and scale survive.

## What This Simplification Omits

- The source table of mathematical articles, most of the interpretation labels I.10.ai–I.10.ar, the detailed null-quadric rulings, the joint-eigenbasis and centraliser computations, and the Summary of Notation and Further Reading.

Kept: the stratum definition and its decomposition with $\Sigma_{00}$; the implication $N=0\Rightarrow B^{2}=-Q_t^{2}$ and the $Q_t\neq0$ equivalence; the eigenvalue-sum and eigenvalue-product argument; the discriminant $4Q_t^{2}$ and the determinant/discriminant contrast; both gradients and the transversality; the dimension counts, openness, density, smoothness, connectedness and apex removal; the boundary as the nilpotent directions; the sixty-element check with $5.2\times10^{-14}$ and $2.0\times10^{-15}$; the five-description table with what each fixes; the bijection and the primitivity consequence; the factorisation with $\digamma_{\mathrm{scl}}=2Q_t$, $\vec\zeta=\vec Q/Q_t$ and $\vec\zeta^{2}=e_t$; the idempotent's $\tfrac12$, $0$ and $-\tfrac14$; the root-of-$+1$ versus isotropic contrast; the uniqueness of the idempotent per line with the $\digamma_{\mathrm{scl}}=2$ and $i$ misses at $1.55$ and $1.10$; the canonical section; the bundle over the quadric with the minus-two-points count and the celestial two-sphere; homogeneity and the boundary-of-invertibles reading; the characteristic polynomial, both spectral idempotents summing to $e_t$, the linear powers with $1.9\times10^{-10}$ and $8.9\times10^{-15}$; the zero-eigenvalue disclaimer; the zero modulus, the no-inverse and no-logarithm identities with $3.4\times10^{-13}$; the flow formula with all three gaps; the survives/fails complement; both operators' squares, ranks and kernels with the Peirce diagonals and the frozen line; the material region with its dimension count and apex; the one-versus-two equation count; the Hermitian projector and celestial sphere; the $\zeta\zeta^{\dagger}$ factorisation with $3\times10^{-15}$ and the phase invariance; the no-helicity argument; the frequencies $2iE$ and $0$ with the ratio $e^{-2\theta_{\mathrm{rap}}}$; the light-ray summary; the two-null-momentum mass with $7.1\times10^{-15}$; and all six disclaimers.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
