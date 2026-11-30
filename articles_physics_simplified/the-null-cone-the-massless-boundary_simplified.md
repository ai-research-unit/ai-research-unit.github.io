# __The Null Cone: The Massless Boundary (simplified)__

----> <a href="../articles_physics/the-null-cone-the-massless-boundary.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The null cone — the determinant-zero set, $\{N(\tilde X)=0\}$ with $N(\tilde X)=X_t^{2}+X_x^{2}+X_y^{2}+X_z^{2}=\det\mathsf M_2(\tilde X)$ — is the boundary of every mass shell, and every massless statement of the block is a statement about it: its projectivisation is the sky, its rays come from spinors up to a phase, and it is reached only at infinite rapidity.

## The Load-Bearing Ideas

### 1. Three descriptions of one cone

| description | what it is | structure |
|---|---|---|
| complex | $\{\tilde X\in\mathbb{C}^{4}:N(\tilde X)=0\}$ | a quadric, complex dimension three, smooth away from its vertex, irreducible |
| real | the Hermitian slice $Q_t=q_t$, $Q_j=iq_j$, $N=q_t^{2}-(q_x^{2}+q_y^{2}+q_z^{2})$ | the light cone, real dimension three, two components once the vertex is removed |
| projected | the cone's rays | the Klein quadric $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$ over $\mathbb{C}$, the two-sphere over $\mathbb{R}$ |

The form $N$ ($\langle\tilde X\rangle_{\natural}$, the norm) is complex-bilinear, symmetric, non-degenerate and of rank four, and the cone is its zero set. The real slice where the norm is an interval is the Hermitian one, with inertia $(1,3)$ — that is the informational form of a four-vector, real time coefficient; multiplying by $i$ gives the material form $\tilde P_\Phi=i\tilde P$, anti-Hermitian, and the multiplication flips the sign of the norm,

$$
N(i\tilde P)=-N(\tilde P)=-\frac{E^{2}}{c^{2}}+\lvert\vec p\rvert^{2}.
$$

The two forms have the same zero set, so the real light cone is common to both: three-dimensional, and with the vertex removed it has two components, the future and the past cones. Why the descriptions differ: the complex cone is one connected quadric, while the real cone splits into two halves because the real form is indefinite — the one minus is $i^{2}=-1$ on the time slot — and it is the *sign of the time component* that separates them. That sign is what "future" and "past" mean, and it is lost in the complexification.

### 2. A null direction is a spinor up to a phase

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

### 3. The projectivisation, and the real sky inside it

Projectivising the complex cone gives the Klein quadric,

$$
\{\tilde X\in\mathbb{CP}^{3}:N(\tilde X)=0\}\cong\mathbb{CP}^{1}\times\mathbb{CP}^{1},
$$

and the two factors are the two spinor chiralities — a complex null direction is a pair of projective spinors, one of each chirality, the same two-factor structure the algebra shows in its two commuting complex triples and in the self-dual/anti-self-dual split of the field strength. For the real cone only one factor survives as a real sphere, and the real sky sits inside the Klein quadric as the set of *conjugate pairs*: a null direction is real precisely when its two spinors are conjugate, so the real points are the fixed set of the conjugation that exchanges the two factors.

### 4. The cone is the boundary of the mass shell

The mass shell of mass $m$ is the hyperboloid $N=m^{2}c^{2}$ in the Hermitian representative and $N=-m^{2}c^{2}$ in the material one — the sign is the representative's and the cone is common to both. Its boundary in the projectivised momentum space is the null cone: as $m\to0$ the hyperboloid approaches the cone and the projectivised hyperboloid approaches the sky, so the sky is the boundary of every mass shell.

A boost of rapidity $\theta_{\mathrm{rpd}}$ acting on a mass $m$ takes it to $(m\cosh\theta_{\mathrm{rpd}},m\sinh\theta_{\mathrm{rpd}})$ in the time and boost directions; as $\theta_{\mathrm{rpd}}\to\infty$ with $m$ fixed both components grow without bound and their ratio tends to one, so the momentum becomes null — the cone is reached at *infinite rapidity*, and it is a limit and not a value.

The stabiliser changes in that limit. For $m>0$ it is $SU(2)$, the rotations about the momentum; for $m=0$ it is $E(2)$, the Euclidean group of the plane — the rotations *and* the two null rotations that shear the momentum. So the little group *grows*, and that growth is why the massless labels are not a limit of the massive ones in the naive sense: the compact part survives, and the two extra generators leave the null momentum fixed without being rotations.

### 5. Why the massless labels are not a term-by-term limit

The massive labels are two numbers — the mass, continuous, and the spin, a half-integer; the massless labels are the helicity, a half-integer, and a continuous parameter the little group's non-compact part carries. The massive module of spin $j$ does not converge to a single massless module as $m\to0$: it splits, the $2j+1$ states falling into helicity multiplets, and the multiplicities diverge as the mass goes to zero because the little group has grown — the limit exists only after a reorganisation. The label space also *folds*: the two Casimirs $N=-m^{2}c^{2}$ and the Pauli–Lubanski scalar are independent for $m>0$ and become dependent on the cone, where $N=0$ makes the Pauli–Lubanski vector proportional to the momentum, with the helicity as the constant — so the massless label set is not the $m\to0$ limit of the massive one.

On the cone the two chiral halves of the fermion carrier stop talking to each other: $W_{\imath}=hP_{\imath}$ (the Pauli–Lubanski vector proportional to the momentum, $h$ the helicity), so the helicity is Lorentz invariant; and because both chiral projectors reduce to the helicity projectors, chirality and helicity coincide. A mass term is the only term in the Dirac equation that couples the two halves, so at $m=0$ the pair $(\tfrac12,0)\oplus(0,\tfrac12)$ degenerates into two independent carriers, one per helicity — which is why the massless fermion's two helicities may be described by separate Weyl fields and the massive one's may not. The coupling that would have to be removed is exactly the mass.

### 6. The conformal group, and what is *not* claimed

The Lorentz group acts on the sky by Möbius transformations,

$$
\xi\mapsto\frac{a\xi+b}{c\xi+d},\qquad \begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL_2(\mathbb{C}),
$$

so the group of the sky is $SL_2(\mathbb{C})$ on $\mathbb{CP}^{1}$ — the same $SL_2(\mathbb{C})$ the block has been studying as the group of unit-norm elements of the biquaternion algebra. The Möbius action is two-to-one from $SL_2(\mathbb{C})$ to its projective version, so the sky's conformal group is *smaller* than the biquaternion group by the centre, the biquaternion group's extra element being the sign: the double cover is invisible on the sky and visible in interference.

What is *not* claimed is that the biquaternion group is the four-dimensional conformal group. That group is larger than the Lorentz group — it adds dilations and special conformal transformations — and it is not the biquaternion group and is not contained in it. What the biquaternion group supplies is the Lorentz part and the sky's Möbius action; the rest is an extension. The true claim is that $SL_2(\mathbb{C})$ acts conformally on the sky and that the sky is the boundary of compactified Minkowski space; the false one is that the algebra's group *is* the four-dimensional conformal group.

## What the Article Does Not Claim

- The biquaternion group is not the four-dimensional conformal group, and the conformal group is not contained in it.
- The null cone is not reached at finite rapidity: it is a limit, not a value.
- The massless representations are not the term-by-term limit of the massive ones; the limit exists only after a reorganisation.
- The phase of a null spinor is not observable in the direction, only in interference.

## Five-Sentence Summary

1. The null cone is the determinant-zero quadric — complex dimension three over $\mathbb{C}$ and a two-component light cone in the real slice, whose splitting is the sign of the time component.
2. Its rays are spinor outer products up to a phase, giving the sky $S^{2}\cong\mathbb{CP}^{1}$ in the real case and the Klein quadric $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$ — the two chiralities — over $\mathbb{C}$.
3. The cone is the boundary of every mass shell, reached at infinite rapidity, where the little group grows from $SU(2)$ to $E(2)$.
4. That growth, and the folding of the two Casimirs into one, is why the massless labels are helicity plus a continuous parameter and not the term-by-term limit of the massive ones, and why the two chiral halves separate at $m=0$.
5. The Lorentz group acts on the sky by Möbius transformations, so the sky's conformal group is the projective biquaternion group — while the four-dimensional conformal group is larger and not contained in the algebra's group.

## One-Sentence Version

The null cone is the determinant-zero quadric whose rays are spinors up to a phase and whose projectivisation is the sky, and it is the boundary at which the little group grows and the massless labels replace the massive ones.

## What This Simplification Omits

- The cross-references to the isomorphism, frame-transformation, matrix-model, Wigner-classification and little-group articles, and the Summary of Notation and Further Reading.

Kept: the norm as the trace form and the determinant with rank four; the complex cone's dimension, smoothness away from the vertex and irreducibility; the Hermitian slice with inertia $(1,3)$, the material flip of sign under multiplication by $i$, the shared zero set and the two components; the indefinite-form explanation of future and past; directions as classes modulo positive real factors; the rank-one factorisation in both forms with $\xi$ up to $e^{i\alpha}$ and the real trace; the phase's invisibility in the direction and its role in interference and in the double cover; $S^{2}\cong\mathbb{CP}^{1}$; the Klein quadric with its two chiral factors and the conjugate-pair real locus; the mass-shell boundary in both representatives; the boost asymptotics $(m\cosh\theta_{\mathrm{rpd}},m\sinh\theta_{\mathrm{rpd}})$ at infinite rapidity; the $SU(2)\to E(2)$ growth with the two extra null rotations; both label sets; the module splitting with $2j+1$ states and diverging multiplicities; the Casimir folding and $W_{\imath}=hP_{\imath}$; chirality equal to helicity with the mass as the only coupling and the $(\tfrac12,0)\oplus(0,\tfrac12)$ degeneration; the Möbius action with $SL_2(\mathbb{C})$ and its two-to-one projective version; and the true and false conformal claims.
