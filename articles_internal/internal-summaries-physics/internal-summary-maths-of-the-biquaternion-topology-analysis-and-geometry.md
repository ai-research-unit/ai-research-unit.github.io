# __Internal Summary of the Biquaternion Topology, Analysis and Geometry__

## Introduction

**What this file is.** A compressed map of the last three subsections of the maths category *Biquaternions*: Topology (4 articles), Analysis (19), Geometry (16). It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source articles named at the end of the section.

**What the three sections share.** One ambient space with one norm,

$$
\|\tilde Q\|=\Bigl(\sum_{{\imath}}|Q_{\imath}|^{2}\Bigr)^{1/2}=\Bigl(\sum_{\imath} q_{\imath}^{2}+(q'_{\imath})^{2}\Bigr)^{1/2},\qquad \mathbb{B}\cong\mathbb{R}^{8},
$$

and that is where the agreement stops. Topology uses $\|\cdot\|$. Analysis uses the *quadratic* form $N$. Geometry uses the *indefinite* form $\mathrm{Kr}$. Three sections, three forms, and this file keeps them apart on purpose.

**The one-sentence version.** One space carries three forms, and each section of the block uses exactly one: the norm for topology, the quadratic form for analysis, the indefinite form for geometry.

## 1. Topology

**The space.** $\mathbb{B}$ with the Euclidean topology of $\mathbb{R}^8$; all norms equivalent:

$$
c\|x\|_1\le\|x\|_2\le C\|x\|_1 .
$$

**The group of invertibles.**

$$
\mathbb{B}^{\times}=\{\tilde Q:N(\tilde Q)\neq0\}
$$

is open and dense, and it is a topological group under multiplication and inversion.

**The zero-divisor cone.**

$$
\mathcal N=\{\tilde Q:\langle\tilde Q\rangle_{\natural}=0\},\qquad \mathcal Z=\mathcal N\setminus\{0\},\qquad L=\mathcal N\cap S^{7}_{E},
$$

$$
\boxed{\;L\cong S^{2}\times S^{3}\;}
$$

**The non-trivial claim.** The singular set is not a hypersurface with a smooth link: its link carries two factors, and the two factors are the two independent rulings. Concretely, on the cone

$$
Z_0=Q_t-iQ_z,\quad Z_1=-iQ_x-Q_y,\quad Z_2=-iQ_x+Q_y,\quad Z_3=Q_t+iQ_z,
$$

and the cone is $\{Z_0Z_3-Z_1Z_2=0\}$ — the determinantal variety of rank-one $2\times2$ matrices. So the zero divisors of $\mathbb{B}$ *are* the rank-one matrices, and every singularity statement of the category is a statement about rank.

**Why an agent should care.** $\mathbb{B}^{\times}$ is not connected but open-dense, and its complement is a cone of real dimension $6$ whose link is $S^2\times S^3$. Any "generic" argument must exclude this cone, and the exclusion is not measure-zero-by-accident: the cone is thin, but its *image* under the usual maps is not.

**Source.** `articles_maths/topology-in-the-space-of-biquaternions.md`, `articles_maths/the-euclidean-topology-of-the-biquaternion-algebra.md`, `articles_maths/the-biquaternion-group-of-invertibles-as-a-topological-group.md`, `articles_maths/the-topology-of-the-zero-divisor-cone.md`

## 2. Analysis

**The Dirac-type operator and the D'Alembertian.**

$$
\tilde\nabla_\Phi=\sum_{{\imath}}e_{\imath}\frac{\partial}{\partial Q_{\imath}},\qquad
(\tilde\nabla_\Phi)^{\natural}=\sum_{\imath}\varepsilon_{\imath} e_{\imath}\frac{\partial}{\partial Q_{\imath}},\qquad
\Box_\Phi=\langle\tilde\nabla_\Phi\rangle_{\natural}=\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\bigr)=\sum_{\imath}\frac{\partial^{2}}{\partial Q_{\imath}^{2}},
$$

$$
\boxed{\;\Box_\Phi=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}\;}
$$

**The non-trivial claim.** The factorization is *exact* and it is the reason the algebra is used at all: the second-order operator splits into two first-order ones, so every harmonic function has two regularity classes attached,

$$
\tilde\nabla_\Phi\tilde\Xi_{\mathrm{sp},R}=m\tilde\Xi_{\mathrm{sp},L},\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{\mathrm{sp},L}=m\tilde\Xi_{\mathrm{sp},R},\qquad \lambda=m^{2}.
$$

**Regular (Fueter) functions.**

$$
J_i(\tilde Q)=i\tilde Q,\qquad J_1(\tilde Q)=\vec e_x\tilde Q,\qquad
\tilde\nabla_\Phi F=0 .
$$

**The non-trivial claim.** Regularity is defined against a chosen *complex structure* $J$, and different choices give different theories. The choice $\mathbb{C}[\vec e_x]$,

$$
\mathbb{C}[\vec e_x]=\{ae_t+b\vec e_x\}\cong\mathbb{C}\times\mathbb{C},
$$

is the one that makes the theory split into two planar halves. An agent must record which $J$ it is using; the articles do, and the formulas do not transfer silently between them.

**Integration.** Componentwise, hence trivially linear and additive:

$$
\int_\Omega F\,dV=\sum_{\imath}\Bigl(\int_\Omega F_{\imath}\,dV\Bigr)e_{\imath} .
$$

**The non-trivial claim.** There is no quaternionic Stokes theorem in this setting; the integral is eight real integrals. Any Stokes-type statement in the corpus is a statement about a *real* form on $\mathbb{R}^8$, and should be read that way.

**The exponential and the Lie group.**

$$
\mathbb{B}^{\times}_1=\{\tilde Q:\langle\tilde Q\rangle_{\natural}=1\},\qquad Z(\mathbb{B}^{\times}_1)=\{\pm e_t\}\cong\mathbb{Z}/2 .
$$

**The non-trivial claim about the exponential.** $\exp:\mathbb{B}\to\mathbb{B}^{\times}$ is surjective, and $\exp:\mathbb{B}_0\to\mathbb{B}^{\times}_1$ is **not**. The obstruction is a single element: $Q_t=-1$ with $B=0$, that is a non-semisimple element with repeated eigenvalue $-1$, has no logarithm with zero real part. Failure of surjectivity is not failure of generation: $\mathbb{B}^{\times}_1$ is connected and $\exp$ is a local diffeomorphism at $0$, so the exponentials still generate the group. An agent that needs a logarithm must check the scalar part, not the norm.

**Elementary functions.** They all close through one scalar,

$$
B=\sqrt{Q_x^{2}+Q_y^{2}+Q_z^{2}},\qquad \langle\tilde Q\rangle_{\natural}=Q_t^{2}+B^{2},
$$

that is, through the same discriminant that controls the spectrum.

**Source.** `articles_maths/biquaternion-analysis.md`, `articles_maths/the-first-order-root-of-the-biquaternion-d-alembertian.md`, `articles_maths/biquaternion-regular-functions.md`, `articles_maths/fueter-theory-for-biquaternions.md`, `articles_maths/the-two-sided-derivative-over-the-biquaternion-algebra.md`, `articles_maths/remarkable-subspaces-and-the-analysis.md`, `articles_maths/biquaternion-integration.md`, `articles_maths/biquaternion-lie-group-and-exponential-structure.md`, `articles_maths/biquaternion-elementary-functions.md`, `articles_maths/biquaternion-higher-special-functions.md`

## 3. Harmonic Analysis

**The kernel.**

$$
W(t,\omega)=\exp(-2\pi i\tilde Z\omega t),\qquad \tilde Z^{2}=e_t,\qquad
W(t,\omega)=e^{-2\pi i\omega t}\tilde\Pi_{\mathrm{id},+} + e^{+2\pi i\omega t}\tilde\Pi_{\mathrm{id},-} .
$$

**The non-trivial claim.** The Fourier kernel is not a scalar exponential: it is a *pair* of opposite scalar exponentials placed on the two Peirce idempotents. So the biquaternion Fourier transform is two scalar transforms acting on the two minimal left ideals, and the operator is diagonal in the Peirce basis but not in the coordinate basis.

**The three kernel placements.** The kernel can sit on the left, on the right, or on both sides:

$$
W\!\cdot F,\qquad F\!\cdot W,\qquad W_L\,F\,W_R ,
$$

**The non-trivial claim, and the sentence that must not be written.** The three transforms are never equal except on the zero function, and the two-sided transform is *not* a one-sided transform applied twice. The distance between them is a commutator, and its size is the distance of the symbol from the plane of the root. The distinction is invisible for scalar-valued functions and visible for biquaternion-valued ones.

**The plane of the root.** For a pure root $R$ with $R^{2}=-e_t$, the commutant is exactly

$$
C(R)=\mathrm{span}_{\mathbb{C}}\{e_t,R\},\qquad \dim_{\mathbb{R}}C(R)=4,
$$

and conjugation by $W$ fixes $C(R)$ pointwise. So the transform decomposes along a four-dimensional commutative plane and its four-dimensional complement; the projections onto the two are orthogonal only for the **Hermitian** root, and oblique otherwise.

**Inversion, and where it fails.**

$$
P(D)f=g\ \Longrightarrow\ f=\mathcal F^{-1}\bigl(\mathcal F[g]/\mathcal F[P]\bigr),
$$

with the inversion integral carrying **poles**, **tails** and a **degenerate set**:

$$
\sigma^{-1}=\frac{\tilde\sigma}{N(\sigma)} .
$$

**The non-trivial claim.** The degenerate set is exactly the zero-divisor cone of the symbol. So Fourier inversion on $\mathbb{B}$ has the same failure set as the algebra itself — a single cone, met three times: in the symbol, in the inversion, and in the topology section.

**Bochner and the modular theory.**

$$
\langle\tilde Q\tilde Q_4,\tilde Q_3\rangle=\langle\tilde Q_4,\tilde Q^{*}\tilde Q_3\rangle,
$$

$$
\boxed{\;S(\tilde Q\,z)=\tilde Q^{*}z,\qquad\text{that is}\qquad S(\tilde Q)=\tilde Q^{*}\ \text{on }\mathbb{B}\;}
$$

$$
\langle S\tilde Q_1,S\tilde Q_2\rangle=\overline{\langle\tilde Q_1,\tilde Q_2\rangle},\qquad \|S\tilde Q_1\|=\|\tilde Q_1\| .
$$

**The non-trivial claim.** The involution $*$ *is* the Tomita operator of the trace form, and the conjugate operator is $F=S^{*}=S$. Since $S^{2}=\mathrm{id}$, the modular operator $\Delta=S^{*}S$ is the identity: the reference state is tracial and the modular group is trivial. So the whole Tomita–Takesaki machinery collapses here, and any modular flow quoted in the physics sectors comes from a different weight, not from this one. This is the shortest bridge in the corpus between the algebra and operator-algebra language, and it is a bridge with a trap.

**Source.** `articles_maths/biquaternion-discrete-harmonic-analysis.md`, `articles_maths/biquaternion-continuous-harmonic-analysis.md`, `articles_maths/relations-between-the-biquaternion-exponential-and-the-fourier-kernel.md`, `articles_maths/three-kernel-placements-of-the-biquaternion-fourier-transform.md`, `articles_maths/inversion-of-the-biquaternion-fourier-transform-poles-tails-and-the-degenerate-set.md`, `articles_maths/biquaternion-fourier-inversion-on-the-degenerate-set.md`, `articles_maths/the-bochner-theorem-for-the-biquaternion-transform-the-hermitian-form-and-the-root.md`, `articles_maths/the-biquaternion-algebra-and-the-krein-von-neumann-property.md`, `articles_maths/the-tomita-operator-and-the-j-modular-pair-for-the-biquaternion-algebra.md`

## 4. Geometry

**Rotations and Lorentz transformations.**

$$
\mathbb{B}^{\times}_1/\{\pm e_t\}\cong SO^{+}(1,3),\qquad
\boxed{\;\mathbb{B}^{\times}_1\cong\mathrm{Spin}(1,3),\qquad \mathbb{B}_0\cong\mathfrak{so}(1,3)\;}
$$

$$
\tilde Q\mapsto\tilde u\,\tilde Q\,\tilde u^{-1},\qquad \mathrm{H}_{\tilde Q}(\tilde Q_3)=\tilde Q\,\tilde Q_3\,\tilde Q^{*}.
$$

**The non-trivial claim.** The same algebra gives both the Euclidean rotation group and the Lorentz group, and the difference is which *real form* of the unit sphere is taken: $N=1$ gives $\mathrm{SL}_2(\mathbb{C})=\mathrm{Spin}(1,3)$, while the Hermitian condition gives the compact $\mathrm{SU}(2)$. The physics sectors of the corpus are the two real forms, not two theories.

**Versors and the Clifford algebra.**

$$
\mathbb{B}_\Psi=\{\tilde Q:\tilde Q^{*}=\tilde Q\},\qquad \mathbb{B}_\Phi=\{\tilde Q:\tilde Q^{*}=-\tilde Q\},
$$

$$
\boxed{\;\mathrm{Cl}^{+}\cong\mathbb{B},\qquad \mathrm{Cl}(V)=\mathbb{B}\oplus\mathbb{B}\zeta\;},\qquad
\mathrm{Pin}=\{\tilde U:\langle\tilde U\rangle_{\natural}=\pm1\},\qquad \mathrm{Spin}=\mathrm{Pin}\cap\mathrm{Cl}^{+}.
$$

**The unitary group.**

$$
\mathrm{U}(\mathbb{B})=\{\tilde Q:\tilde Q^{*}\tilde Q=e_t\},\qquad
\tilde Q=A\,\tilde q,\ \ A\in\mathbb{C},\ |A|=1,\ \tilde q\in\mathbb{H},\ |\tilde q|=1,
$$

$$
\boxed{\;\mathrm{U}(\mathbb{B})\cong\bigl(S^{1}\times S^{3}\bigr)/\{\pm e_t\}\cong U(2)\;},\qquad
\boxed{\;\mathrm{U}(\mathbb{B})/T^{2}\cong P^{1}\cong S^{2}\;}
$$

**The Krein isometry group.**

$$
\langle T\tilde Q_2,T\tilde Q_1\rangle_{\natural*}=\langle\tilde Q_2,\tilde Q_1\rangle_{\natural*}\ \Longrightarrow\
\boxed{\;U_{J}(\mathbb{B})=\{T:T^{*}ET=E\}\cong\mathrm{U}(1,3)\;}
$$

$$
\boxed{\;L_{\tilde Q}\ \text{is }J\text{-unitary}\iff\tilde Q\in S^{1}e_t,\qquad R_{\tilde Q}\ \text{is }J\text{-unitary}\iff\tilde Q\in S^{1}e_t\;}.
$$

**The non-trivial claim, and the sharpest one of the section.** Of the two one-sided families, only the *central* scalars are Krein-unitary, and the sandwich is Krein-unitary only on the same scalars. So the indefinite geometry is rigid where the definite geometry is flexible: $\mathrm{U}(4)$ acts on all of $\mathbb{B}$, and $\mathrm{U}(1,3)$ acts on the two-sided operators only through $S^{1}$. This explains why the Krein articles produce Cartan decompositions and level sets rather than orbit classifications.

**The level sets.**

$$
\{\tilde Q:\langle\tilde Q,\tilde Q\rangle_{\natural*}=1\}\cong S^{1}\times\mathbb{R}^{6},\qquad
\{\tilde Q:\langle\tilde Q,\tilde Q\rangle_{\natural*}=-1\}\cong S^{5}\times\mathbb{R}^{2},
$$

$$
\{\langle\tilde Q,\tilde Q\rangle_{\natural*}=0\}=C(S^{1}\times S^{5}),\qquad
\mathrm{U}(1,3)/\bigl(\mathrm{U}(1)\times\mathrm{U}(3)\bigr)=\mathbb{CH}^{3}.
$$

**The non-trivial claim.** The two level sets have different topology and different stabilisers: the timelike one is a hyperboloid of one sheet times a circle, the spacelike one a five-sphere times a plane. There is no single "hyperbolic space" here, and a formula lifted from one to the other will be wrong.

**Source.** `articles_maths/biquaternion-rotations-and-lorentz-transformations.md`, `articles_maths/biquaternion-versors-and-the-orthogonal-group.md`, `articles_maths/biquaternion-automorphisms-and-derivations.md`, `articles_maths/the-unitary-group-of-the-biquaternion-algebra.md`, `articles_maths/the-krein-isometry-group-and-its-cartan-decomposition.md`, `articles_maths/the-krein-level-sets-and-the-hyperbolic-structure.md`

## 5. Fractal Geometry

**The quadratic map.**

$$
F_{\tilde C}(\tilde Q)=\tilde Q^{2}+\tilde C,\qquad p_0(\tilde Q)=\tilde Q,\qquad p_{n+1}=p_n^{2}+\tilde C .
$$

**The two left/right variants.**

$$
\tilde Q_1\mapsto\tilde Q_3\tilde Q_1+\tilde C\ \ (\text{left}),\qquad \tilde Q_1\mapsto\tilde Q_1\tilde Q_3+\tilde C\ \ (\text{right}),
$$

which are *different* dynamics because of the non-commutativity.

**The singular Julia sets.**

$$
\boxed{\;\tilde Q^{2}=2Q_t\,\tilde Q\quad\text{on the cone}\;}
$$

$$
\boxed{\;F_{\tilde C}(\lambda\tilde\Pi_{\mathrm{id}})=\lambda^{2}\tilde\Pi_{\mathrm{id}}+\tilde C e_t\;},\qquad
\Sigma_{\tilde C}=J_{\tilde C}\cap\Sigma(\mathbb{B}),\qquad
\{\tilde\Pi_{\mathrm{id}}:\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}\}\subset J_0\cap\mathcal Z .
$$

**The non-trivial claim.** On the idempotent lines the dynamics is the scalar map $\lambda\mapsto\lambda^2$; so the fractal is *foliated by copies of the Mandelbrot set*, one per idempotent, and the zero-divisor cone contains the entire idempotent variety inside $J_0$. This is the structural reason the biquaternion Julia sets are much bigger than their complex counterparts.

**The dimensions.**

$$
\boxed{\;\dim_H\mathcal K_0=8,\qquad \dim_H J_0=7\;}
$$

$$
\boxed{\;\dim_H\bigl(J_{\tilde C}\cap W_{\tilde\Pi_{\mathrm{id}}}\bigr)=\max\bigl(\dim_H J_{C_1}+\dim_H K_{C_2},\ \dim_H K_{C_1}+\dim_H J_{C_2}\bigr)\;}
$$

$$
\dim_H\mathcal K_{Ce_t}\le4+2\alpha,\qquad \dim_H\bigl(J_{Ce_t}\cap\mathbb{C}e_t\bigr)=\dim_H J_{C}.
$$

**The non-trivial claim.** $\dim_H J_0=7$ in a space of real dimension $8$: the filled Julia set is full-dimensional and the Julia set is a hypersurface. In $\mathbb{C}$ the corresponding numbers are $2$ and $1$. So the fractal geometry of the biquaternions is *generic*, not exceptional, and the restriction to a complex slice recovers the classical values exactly.

**Source.** `articles_maths/the-biquaternion-quadratic-map-and-its-julia-sets.md`, `articles_maths/the-biquaternion-mandelbrot-set-and-the-connectedness-locus.md`, `articles_maths/the-slices-of-the-biquaternion-julia-sets.md`, `articles_maths/the-escape-radius-and-the-greens-function-for-the-biquaternions.md`, `articles_maths/the-zero-divisors-and-the-singular-julia-sets.md`, `articles_maths/the-matrix-element-representation-and-the-biquaternion-dynamics.md`, `articles_maths/the-idempotent-decomposition-and-the-split-fractal-of-the-biquaternions.md`, `articles_maths/the-biquaternion-iterated-function-systems.md`, `articles_maths/the-hausdorff-dimension-of-the-biquaternion-julia-sets.md`, `articles_maths/the-biquaternion-holomorphic-dynamics-and-the-jacobian.md`

## Summary

**The three sections in six formulas.**

$$
L\cong S^{2}\times S^{3},\qquad
\Box_\Phi=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi,\qquad
S=\,*,
$$

$$
\mathbb{B}^{\times}_1\cong\mathrm{Spin}(1,3),\qquad
U_J(\mathbb{B})\cong\mathrm{U}(1,3),\qquad
\dim_H J_0=7 .
$$

**Five results to keep.** The zero-divisor cone is the rank-one locus, and its link is $S^2\times S^3$. The D'Alembertian is a product of two first-order operators, and regularity depends on a chosen complex structure. The Fourier kernel is two scalar exponentials on the two Peirce idempotents, and inversion fails on the symbol's cone. The involution is the Tomita operator. The indefinite geometry is rigid: only $S^1$ acts two-sidedly, and the Julia sets are full-dimensional.

**Three refusals.** There is no quaternionic Stokes theorem here. There is no single Fourier transform: three kernel placements, three theorems. There is no single hyperbolic space: the two Krein level sets are not isometric.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\nabla_\Phi$, $\Box_\Phi$ | first-order operator, its square |
| $N$, $\mathrm{Kr}$ | quadratic, indefinite form |
| $W(t,\omega)$ | Fourier kernel |
| $S$, $J$ | Tomita operator, modular conjugation |
| $\mathcal N$, $\mathcal Z$, $L$ | null cone, cone minus origin, its link |
| $J_{\tilde C}$, $\mathcal K_{\tilde C}$ | Julia set, filled Julia set |

## Further Reading

Core: `topology-in-the-space-of-biquaternions`, `the-topology-of-the-zero-divisor-cone`, `the-first-order-root-of-the-biquaternion-d-alembertian`, `biquaternion-continuous-harmonic-analysis`, `the-tomita-operator-and-the-j-modular-pair-for-the-biquaternion-algebra`, `biquaternion-rotations-and-lorentz-transformations`, `the-hausdorff-dimension-of-the-biquaternion-julia-sets`.
