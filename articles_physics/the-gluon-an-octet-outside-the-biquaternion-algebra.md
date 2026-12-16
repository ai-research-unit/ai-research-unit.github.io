# __The Gluon: An Octet Outside the Biquaternion Algebra__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-gluon-an-octet-outside-the-biquaternion-algebra_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The gluon is the connection of the strong interaction: massless, electrically neutral, non-singlet, and eightfold degenerate, transforming in the adjoint representation of $SU(3)$. It is the object that closes this subcategory, because it is the connection the framework cannot host. The companion article *The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators* establishes the general theorem; this article works out the gluon case, states the three distinct ways in which the octet fails to fit, and records the one structure that would carry it and the price of reaching it.

The result is a boundary, and it is sharp. The algebra $\mathbb{B}\cong M_2(\mathbb{C})$ is eight-dimensional over the reals, so the number eight is not by itself the obstruction; the obstruction is that the **compact** Lie structure inside the algebra is four-dimensional. The maximal compact subalgebra of $\mathbb{B}$ under the commutator is
$$
\mathrm{U}(2)=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2),
\qquad
\dim_\mathbb{R}\mathrm{U}(2)=4 ,
$$
whereas the compact algebra of the strong group is
$$
\mathrm{SU}(3),
\qquad
\dim_\mathbb{R}\mathrm{SU}(3)=8 ,
$$
and there is no eight-dimensional compact subalgebra to be found. The algebra therefore reaches $SU(2)\times \mathrm{U}(1)$ and not $SU(3)$; the Standard Model's symmetry group has the factors $SU(3)\times SU(2)\times \mathrm{U}(1)$, and the framework reaches the last two and not the first. The gluon's **free kinematics**, by contrast, is reached completely: a single gluon, with its index fixed, is a massless spin-one field, and the framework's material vector carries it exactly as it carries the photon. What is outside the algebra is the **triplet multiplet** — the triplet of lines and the octet of gluons — not the free propagation of one of them.

The article is organised as follows. A first section transcribes the gluon's standard field theory: the eight fields, the field strength, the self-couplings, the invariant tensors, asymptotic freedom and confinement. A second section states what the framework reaches, namely the free kinematics of a single constituent. A third section establishes the obstructions, one at a time: the dimension of the compact algebra, the dimension of the modules, the symmetric invariant tensor, and the failure of the octonion route through non-associativity. A fourth section records the enlarged carrier in which the octet can be embedded and identifies the price — the index becomes external data. A fifth section places the result as the ceiling of the category and points to the informational interpretation of confinement.

We use the conventions of the companion articles: the algebra, the invertibles, the sectors, the gradient and the d'Alembertian are those of *Algebra and Element Conventions*, *Frame and Metric Conventions* and *Operator and Calculus Conventions*, and none is restated here. The compact factor is $\mathrm{U}(2)=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$ with $\mathrm{SU}(2)=\mathrm{span}_\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\}$, $[e_a,e_b]=2\sum_c\varepsilon_{abc}e_c$ and $T_a=\tfrac12 e_a$; the covariant derivative is $D_{\imath}=\partial/\partial R_{\imath}+i\kappa\mathcal{A}_{\imath}$ with $\kappa=2\pi q$, and the non-abelian curvature is $F_{\imath\jmath}=\partial\mathcal{A}_{\jmath}/\partial R_{\imath}-\partial\mathcal{A}_{\imath}/\partial R_{\jmath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$, from the companion articles. Every framework formula carries $\kappa=2\pi q$ explicitly, and the units are the original Planck ones, $c=1$ and $h=1$; in the strong-interaction formulae $g_s$ denotes the standard QCD coupling and the standard symbols $f_{abc},d_{abc}$ the $\mathrm{SU}(3)$ invariant tensors; the framework's coupling is $\kappa$ where it appears in the algebra's expressions. Matrix traces on the group factor are written $\mathrm{Tr}$, distinct from the informational pairing formula of *Norm and Pairing Conventions*.

- Companion article *The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators*, for the general theorem of which this article is the gluon case.
- Companion article *Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The $\mathrm{SU}(3)$ Wall, Restated*, for the placement of the strong sector in the framework and the list of open problems.
- Companion article *Non-Abelian Connections in Biquaternionic Form*, for the connection, the curvature and the structure constants of the compact factor.
- Companion article *The Yang–Mills Equation in Biquaternionic Form*, for the field equation and covariant conservation.
- Companion article *The Photon in Biquaternionic Form*, for the free kinematics of a massless spin-one field.
- Companion article *Maxwell's Equations in the Biquaternionic Formulation*, for the abelian system the free gluon satisfies component by component.
- Companion article *The Field-Strength Biquaternion and Its Invariants*, for the field-strength biquaternion and the Lorentz invariants.
- Companion article *The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane*, for the helicity decomposition of the material vector.
- Companion article *Integer-Spin Quantization and the Adjoint Action on the Material Sector in Biquaternionic Form*, for the spin-one representation and the charge eigenvalues.
- Companion article *Higher Spin from Tensor Products: Why the Biquaternion Algebra Admits Only Spin 0 and One-Half*, for the matter side of the spin ceiling.
- Companion article *The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$*, for the factor-by-factor comparison with the Standard Model symmetry group.

**The octet is inside the carrier's group and still outside the algebra.** The strong group sits in $\mathfrak{su}(4)$ as $\mathbf8_0\subset\mathbf{15}$, which is $8=15-1-6$: the gluons share the adjoint with the $B$-$L$ boson and the six leptoquarks. The algebra's own action still cannot carry it, because $\mathfrak{su}(4)\cap\operatorname{Comm}L(\mathbb H)=\mathfrak{su}(2)$ — so the larger group does not remove the obstruction; it turns the octet into the residual of a group rather than an object outside every group. The tier is T3.

**This article's title is a Layer-A sentence, and the frame does not contradict it.** "Outside the algebra" means not an element of $\mathbb B$ and not $\mathbb B$-linear, and that stays true. **The frame's claim is that the octet has an address**: $\mathrm{SU}(3)$ acts on a formal copy of the four-dimensional carrier as $\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb C e_t)$, and each of its eight generators is a sum of two or three Conway words $e_{\imath}[\,]e_{\jmath}$, none of them a single product. **So the octet is outside the algebra and inside the carrier's group, and both are the same fact read at two layers** — the gluon belongs to a group that the algebra's carrier and split supply and whose generators are endomorphisms the algebra does not contain. **Nothing in this article is retracted, and one sentence must be added: containment was never the test.**

## The Gluon in Standard Quantum Chromodynamics

### The Field and Its Action

Quantum chromodynamics is the connection theory of the group $SU(3)$ with coupling $g_s$, whose connections are eight massless vectors $G_{\imath a}$, $a=1,\dots,8$, one for each generator $\digamma_{\mathrm{gmn},a}/2$ of $\mathrm{SU}(3)$. The action is
$$
S_{\mathrm{QCD}}=-\frac14\int d^4r\,\sum_a G_{\imath\jmath a}G_{\imath\jmath a},
\qquad
G_{\imath\jmath a}=\frac{\partial}{\partial R_{\imath}}G_{\jmath a}-\frac{\partial}{\partial R_{\jmath}}G_{\imath a}+g_s\sum_{b,c}f_{abc}G_{\imath b}G_{\jmath c} ,
$$
where $f_{abc}$ are the structure constants of $\mathrm{SU}(3)$, defined by
$$
[\digamma_{\mathrm{gmn},a},\digamma_{\mathrm{gmn},b}]=2i\sum_c f_{abc}\digamma_{\mathrm{gmn},c} ,
\qquad
\{\digamma_{\mathrm{gmn},a},\digamma_{\mathrm{gmn},b}\}=\frac{4}{3}\delta_{ab}I+2\sum_c d_{abc}\digamma_{\mathrm{gmn},c} ,
$$
where $\digamma_{\mathrm{gmn},a}$ are the Gell-Mann matrices, normalized by $\mathrm{Tr}(\digamma_{\mathrm{gmn},a}\digamma_{\mathrm{gmn},b})=2\delta_{ab}$. The first tensor is totally antisymmetric and the second totally symmetric; both are invariants of the group. The values of the nonzero independent components are
$$
f_{123}=1,
\qquad
f_{147}=f_{246}=f_{257}=f_{345}=\tfrac12,
\qquad
f_{156}=f_{367}=-\tfrac12,
\qquad
f_{458}=f_{678}=\tfrac{\sqrt3}{2},
$$
$$
d_{118}=d_{228}=d_{338}=\tfrac{1}{\sqrt3},
\qquad
d_{146}=d_{157}=d_{256}=d_{344}=d_{355}=\tfrac12,
\qquad
d_{247}=d_{366}=d_{377}=-\tfrac12,
$$
$$
d_{448}=d_{558}=d_{668}=d_{778}=-\tfrac{1}{2\sqrt3},
\qquad
d_{888}=-\tfrac{1}{\sqrt3},
$$
and these values were recomputed directly from the Gell-Mann matrices as a check: all the listed $f$ components were reproduced with the signs above, all the listed $d$ components with the values above, the imaginary parts of the extracted tensors were zero to machine precision, and the adjoint Casimir extracted from the structure constants was
$$
\sum_{c,e}f_{ace}f_{bce}=C_2(G)\,\delta_{ab},
\qquad
C_2(G)=3 ,
\qquad
C_2(\text{fundamental})=\frac{N^2-1}{2N}=\frac43,
\qquad
T(\text{fundamental})=\frac12 .
$$
The gluon is in the adjoint representation, whose dimension is the dimension of the group,
$$
\dim\mathrm{SU}(3)=N^2-1=8 ,
$$
which is the origin of the eight gluons. The action is invariant under the local transformation $G_{\imath a}\mapsto G_{\imath a}-\partial/\partial R_{\imath}\,\Gamma_a-g_s\sum_{b,c}f_{abc}G_{\imath b}\Gamma_c$, and its expansion in powers of the fields contains the three-gluon and four-gluon self-couplings,
$$
\mathcal{L}_{3}\sim g_s\sum_{a,b,c}f_{abc}\sum_{\imath,\jmath}\left(\partial/\partial R_{\imath} G_{\jmath a}\right)G_{\imath b}G_{\jmath c},
\qquad
\mathcal{L}_{4}\sim g_s^2\sum_{a,b,c,d}f_{abe}f_{cde}\sum_{\imath,\jmath}G_{\imath a}G_{\jmath b}G_{\imath c}G_{\jmath d},
$$
so that the gluon is charged under its own symmetry group and interacts with itself.

The fields $G_{\imath a}$ and the field strengths $G_{\imath\jmath a}$ are the standard real QCD fields, and no matrix on the triplet carries a tilde: the tilde marks an element of $\mathbb{B}$, not a matrix. The octet is Lie-algebra-valued, so the potential and the field strength carry a index and take no single-element glyph; a fixed component of the triplet is read through the abelian biquaternion of *The Photon in Biquaternionic Form*.

### Asymptotic Freedom and Confinement

The one-loop beta function of the strong coupling is
$$
\beta_{g_s}=-\frac{g_s^3}{16\pi^2}b_0 ,
\qquad
b_0=\frac{11}{3}C_2(G)-\frac{2}{3}\sum_{\text{Weyl}}T(r)
=11-\frac{2}{3}N_f ,
$$
where the last form is for $N_f$ Dirac quark flavours; the coefficient is positive, $b_0=11$ in the pure theory and $b_0=7$ for six flavours, so the coupling decreases at short distances — **asymptotic freedom** — and grows at long distances. In the long-distance regime the theory confines: non-singlet states are absent from the spectrum and the potential between static triplet sources grows linearly, which on the lattice is the area law of the Wilson loop with a string tension. The two facts, asymptotic freedom and confinement, are the physics of the gluon, and both are properties of the $SU(3)$ structure.

### The Octet as the Adjoint of $SU(3)$

Three facts about the octet are the ones to hold against the algebra. Its dimension is eight, $\dim\mathrm{SU}(3)=8$. Its group is $SU(3)$, whose defining representation is the three-dimensional triplet of the quarks. Its invariant tensors include both the antisymmetric $f_{abc}$ and the symmetric $d_{abc}$, and the latter is a genuinely $SU(3)$ object: for $SU(2)$ the corresponding symmetric invariant vanishes identically. The octet therefore presupposes a three-dimensional module (the triplet) and an eight-dimensional compact algebra.

## What the Framework Reaches: The Free Constituent

The framework reaches the gluon as a free field. Fix a index $a$; the component $G_{\imath a}$ is a massless, electrically neutral, spin-one field whose free equation is the Maxwell equation of the companion articles. The octet's potential and field strength are Lie-algebra-valued, not single elements of $\mathbb{B}$, and neither carries a tilde; they are expanded in the tensor formalism into the components $G_{\imath a}$ and $G_{\imath\jmath a}$, with the index carried explicitly. A fixed component is a massless vector field satisfying the abelian Maxwell equation, and the construction of *The Photon in Biquaternionic Form* and *The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane* applies to it without change: its propagating solutions are the self-dual and anti-self-dual combinations carrying the two helicities $\pm1$. The field-strength invariants $I_1=\vec E^2-\vec B^2$ and $I_2=\vec E\cdot\vec B$ of the companion article govern its Lorentz structure, and the helicity basis is the same.

Two qualifications keep the statement exact.

- **This is the free kinematics, not the triplet multiplet.** What is carried is one massless vector field with a fixed external label; the label is not assigned by the algebra, and the eightfold multiplicity and the $\mathrm{SU}(3)$ symmetry are not produced.
- **The spin-one carrier is a connection, not a matter module.** The higher-spin companion establishes that the algebra's matter modules do not exceed spin one-half; the spin-one objects of this subcategory are connections, and the gluon, like the photon, is a connection. So the fact that the framework carries spin one does not help with the triplet multiplet: the multiplet is a property of the symmetry group, not of the free field.

## The Obstructions to the Octet

### The Dimension of the Compact Algebra

The decisive obstruction is the dimension of the compact part. The algebra is eight-dimensional over the reals, but its elements do not all generate compact one-parameter subgroups. The anti-Hermitian part of $\mathbb{B}$ is the material sector $\mathbb{B}_{\Phi}$ of real dimension four,
$$
\mathbb{B}_{\Phi}=\mathrm{span}_\mathbb{R}\{ie_t,\vec e_x,\vec e_y,\vec e_z\},
\qquad
\dim_\mathbb{R}\mathbb{B}_{\Phi}=4 ,
$$
and the maximal compact subalgebra of $\mathbb{B}$ under the commutator is
$$
\mathrm{U}(2)=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2),
\qquad
\dim_\mathbb{R}\mathrm{U}(2)=4 ,
$$
the compact real form of the complex algebra $\mathrm{GL}(2,\mathbb{C})$, whose Cartan decomposition is $\mathrm{GL}(2,\mathbb{C})=\mathrm{U}(2)\oplus i\,\mathrm{U}(2)$ with both factors of real dimension four. The strong algebra is compact of dimension eight,
$$
\boxed{\;\dim_\mathbb{R}\mathrm{SU}(3)=8\;},
$$
and a compact Lie algebra of dimension eight cannot embed in a compact Lie algebra of dimension four. The same count is visible in the group: the compact group the algebra's structure generates is $\mathrm{U}(2)$, of real dimension four, and $SU(3)$ has real dimension eight. The number eight that suggests an embedding is the real dimension of $\mathbb{B}$, not the dimension of its compact part; the compact part is half the algebra, and the half is $\mathrm{U}(2)$.

It is worth stating why the estimate "eight equals eight, so try to embed" fails even before the modules are examined. An algebra is realized as a subalgebra of $\mathbb{B}$ under the commutator, so an eight-dimensional one would be all of $\mathbb{B}$; but $\mathbb{B}\cong\mathrm{GL}(2,\mathbb{C})$ is not a compact algebra, its maximal compact subalgebra being the four-dimensional $\mathrm{U}(2)$, and an algebra must be compact, because a non-compact redundant direction generates negative-norm states. Every compact subalgebra lies in a maximal compact one, so the compact subalgebras of $\mathbb{B}$ have real dimension at most four, while $\dim_\mathbb{R}\mathrm{SU}(3)=8$. The coincidence of the two numbers eight is the real dimension of $\mathbb{B}$, which is not the size of its compact part. The algebra's symmetry group is therefore $\mathrm{U}(2)$, the electroweak factor and not the group factor.

### The Dimension of the Modules

The second obstruction is on the matter side, and it is stated precisely because it is sometimes overextended. A module over $\mathbb{B}\cong M_2(\mathbb{C})$ is a complex vector space on which the algebra acts linearly, and the algebra's simple module is $\mathbb{C}^2$; every module is a direct sum of copies of it, so every $\mathbb{B}$-module has **even complex dimension**. The triplet of the quarks is three-dimensional over $\mathbb{C}$, so it cannot be an intrinsic $\mathbb{B}$-module: the quarks cannot be given a triplet index by the algebra. This is the module-side statement of the ceiling.

The octet itself, however, has complex dimension eight, which is even, so the module obstruction does **not** exclude the adjoint representation by itself. This distinction matters: the gluon's failure is not that its representation has odd dimension but that the group whose adjoint it is cannot be realized. The module obstruction and the group obstruction are different, and only the first is a counting argument on the representation.

### The Symmetric Invariant

The third obstruction is the invariant tensor. The framework's products supply the antisymmetric structure constants and only those. The commutator of two generators is antisymmetric by construction, and its coefficients are the $f_{abc}$, read off in the compact factor as $f_{abc}=2\varepsilon_{abc}$ in the unnormalized basis $e_a$ in which the connection components are taken, equivalently $f_{abc}=\varepsilon_{abc}$ in the normalized basis $T_a=\tfrac12e_a$, and $[T_a,T_b]=2i\sum_c\varepsilon_{abc}T_c$ for the Hermitian generators $T_a=ie_a\in\mathbb{B}_{\Psi}$; there is no symmetric object in a commutator. The anticommutator can in principle carry a symmetric part, but for the algebra's compact factor it does not: with $T_a=\tfrac12 e_a$ one has
$$
\{T_a,T_b\}=\tfrac14\big(e_ae_b+e_be_a\big)=-\tfrac12\delta_{ab}\,e_t=2\,\mathrm{Sc}(T_aT_b)\,e_t ,
$$
which was verified in the defining representation. The anticommutator is therefore central, proportional to the trace rather than to a generator, and the traceless symmetric invariant of the compact factor — the analogue of the $d_{abc}$ tensor — vanishes,
$$
\boxed{\;d_{abc}=0\;}.
$$
$SU(3)$, by contrast, has a nonzero totally symmetric invariant, the tensor $d_{abc}$ whose independent components were listed above, and it is part of the group's invariant data. A framework whose invariant tensors are exhausted by the antisymmetric $\varepsilon$ supplies the three-gluon and four-gluon vertices in form — they are built from $f$ alone — but not the full invariant tensor algebra of the strong group. The symmetric tensor would have to be imported along with the group.

### The Octonion Route and the Price of Non-Associativity

There is one mathematical structure that is eight-dimensional, carries $SU(3)$, and lies next to the quaternions: the octonions. The octonion algebra $\mathbb{O}$ has real dimension eight, its automorphism group is the exceptional group $G_2$ of dimension fourteen,
$$
\mathrm{Aut}(\mathbb{O})=G_2,
\qquad
\dim G_2=14,
\qquad
G_2\supset SU(3),
\qquad
\dim SU(3)=8 ,
$$
and the imaginary octonions decompose under that $SU(3)$ as $\mathbb{R}\oplus\mathbb{C}^3$ over the reals, which is seven real dimensions, the complexification being the $\mathrm{SU}(3)$ decomposition $\mathbf{1}\oplus\mathbf{3}\oplus\bar{\mathbf{3}}$ — so that an $SU(3)$ structure carrying a triplet is present. Concretely, $SU(3)$ is the subgroup of $G_2$ that fixes one imaginary unit, and the remaining six span the $\mathbb{C}^3$; the multiplication of the seven units is encoded in the Fano plane. This is the standard relationship of the normed division algebras, and it is the reason the octet is tantalizingly close: the next division algebra after $\mathbb{H}$ does contain the strong group $SU(3)$.

The price is associativity. The octonions are **non-associative**,
$$
(xy)z\neq x(yz)
\qquad\text{in general},
$$
and the commutator is no longer a Lie bracket: the Jacobi identity fails,
$$
[[x,y],z]+[[y,z],x]+[[z,x],y]\neq0 \qquad\text{in general}.
$$
The two failures are one failure: on the octonions the Jacobiator is six times the associator,
$$
[[x,y],z]+[[y,z],x]+[[z,x],y]=6\big((xy)z-x(yz)\big),
$$
an identity verified in the standard realization of $\mathbb{O}$, so a nonvanishing associator and a failed Jacobi identity are the same defect of the product. The framework's entire connection construction rests on that identity. The curvature is defined by the commutator of covariant derivatives, $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$; the Bianchi identity is the Jacobi identity of the covariant derivatives; the closure of the algebra and the consistency of the Faddeev–Popov and BRST constructions use it; and the companion article *Connection Curvature and the Bianchi Identity in Biquaternionic Form* takes it as the structural axiom. Without associativity there is no Lie bracket, no curvature from a commutator, no Bianchi identity and no connection theory of the usual kind. Reaching the octet through the octonions would mean giving up associativity, and with it the algebra as the corpus uses it. This is the precise sense in which the octet is **outside the biquaternion algebra**: not merely not contained in it, but contained only in an algebra that does not have the property on which the framework's structure depends.

## The Enlarged Carrier and the Price of Embedding

The octet can always be embedded if the carrier is enlarged. The algebra of $2\times2$ matrices over $\mathbb{B}$ is
$$
\boxed{\;M_2(\mathbb{B})\cong \mathsf{M}_2(M_2(\mathbb{C}))\cong M_4(\mathbb{C})\;},
$$
and the $*$-unitary group of $\mathbb{C}^4$ contains $\mathrm{U}(3)$ and hence $SU(3)$ as a block-diagonal subgroup,
$$
SU(3)\subset \mathrm{U}(3)\subset \mathrm{U}(4),
\qquad
\dim_\mathbb{R}SU(4)=15 .
$$
So an $SU(3)$ connection theory can be written on the enlarged carrier, with the triplet realized in a three-dimensional subspace of the four-dimensional defining space. The price is visible in the statement: the index is then an **external** index, adjoined to the algebra as the extra dimension of $\mathbb{C}^4$, and the symmetry group is a subgroup of the *group of invertibles of the enlarged matrix algebra*, not a structure of $\mathbb{B}$ itself. In the framework's own language, the triplet is not a module over $\mathbb{B}$; it is a module over $M_4(\mathbb{C})$ that happens to be three-dimensional, and the algebra's intrinsic simple module remains $\mathbb{C}^2$. The enlargement therefore does not bring the octet **into** the biquaternion algebra; it puts the octet beside the algebra and declares the extra structure as input. Whether such an enlarged carrier is a natural extension of the framework or an external construction is a question for the symmetry group-ceiling and Standard-Model companions; here the point is only that the embedding exists and costs an external index.

**Where the gluon then lives.** On the enlarged carrier the potential is the $\mathfrak{su}(3)$-valued one-form

$$
\mathcal{A}_{\imath}=g_s\sum_a G_{\imath a}\,\frac{\digamma_{\mathrm{gmn},a}}{2},
$$

a traceless anti-Hermitian $3\times3$ complex matrix, that is, an element of $\mathfrak{su}(3)\subset\mathfrak{u}(3)\subset\mathfrak{u}(4)$. This is the exact sense in which the octet is *outside* $\mathbb{B}$: $\mathcal{A}_{\imath}$ is not an element of the algebra, and not a linear function of one, while it **is** an element of the endomorphism algebra of the enlarged carrier, $M_4(\mathbb{C})\cong M_2(\mathbb{B})$, as a $3\times3$ block with the fourth direction inert. The eight components $G_{\imath a}$ are the eight coordinates of that block, and the group elements of the embedded $\mathrm{SU}(3)$ have explicit closed forms in biquaternion parameters — an ordered product of three exponentials of the antisymmetric, diagonal and diagonal-less symmetric linear functions, with eight parameters, verified $*$-unitary with unit determinant — so the embedding is not merely an existence statement: the finite local transformation $\Omega(x)\in\mathrm{SU}(3)$ and the potential $\Omega^{-1}\partial/\partial R_{\imath}\,\Omega$ can be written out in those parameters. That is what the price of the embedding *is*, item by item: the biquaternion parameters of the closed form are the triplet data, and they are adjoined to the algebra rather than drawn from it. The algebra's own sector is untouched and remains $\mathrm{U}(2)$.

## The Boundary of the Category

The gluon is the boundary of this subcategory, and the boundary is algebraic. The framework's sector is
$$
\mathrm{U}(2)=\mathrm{U}(1)\oplus\mathrm{SU}(2)
\qquad\text{and}\qquad
\mathrm{U}(2)\cong\big(SU(2)\times \mathrm{U}(1)\big)/\mathbb{Z}_2 ,
$$
which is the electroweak factor of the Standard Model's symmetry group $SU(3)\times SU(2)\times \mathrm{U}(1)$; the group factor $SU(3)$ is not reached, and the octet is its marker. Three statements summarise the boundary and they should not be conflated.

- **The free gluon is reached.** A fixed gluon is a massless spin-one material vector; its free equation, its helicity decomposition, its invariants and its quantization are the framework's, as for the photon.
- **The triplet multiplet is not reached.** The octet presupposes the group $SU(3)$, whose compact algebra is eight-dimensional whereas the algebra's compact part is four-dimensional, and whose triplet is a three-dimensional irreducible representation whereas every $\mathbb{B}$-module is even-dimensional.
- **The self-couplings are reached in form, not in triplet data.** The three-gluon and four-gluon vertices have the same Lie-algebraic structure as the framework's $SU(2)$ self-couplings, with $f_{abc}$ in place of $2\varepsilon_{abc}$; the framework supplies the form and would have to import the $SU(3)$ tensors $f_{abc}$ and $d_{abc}$.

The interpretation of the strong-sector results is not this article's. Confinement — the area law of the Wilson loop, the loss of partonic information at long distances, the informational interpretation of the deconfinement transition — belongs to the informational subcategory, and the lattice regularization in which the area law is established belongs to the massive-vector and lattice part of the present subcategory. What this article establishes is the algebraic ceiling: the algebra carries the electroweak factor exactly, carries a single gluon's free kinematics, and does not carry the octet.

## What the Algebra Supplies and What It Imports

**Supplied by the algebra, and recomputed here.** The free kinematics of a fixed gluon, as a massless material vector with the self-dual/anti-self-dual helicity split and the field-strength invariants of the companion articles. The form of the non-abelian self-couplings, as the expansion of the commutator with structure constants $f_{abc}=2\varepsilon_{abc}$ of the compact factor. The obstruction: the maximal compact subalgebra of $\mathbb{B}$ is $\mathrm{U}(2)$ of real dimension four, computed from $\mathbb{B}=\mathrm{U}(2)\oplus i\mathrm{U}(2)$ and from $\mathbb{B}_{\Phi}=\mathrm{span}_\mathbb{R}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$, against $\dim_\mathbb{R}\mathrm{SU}(3)=8$; the module dimension, every $\mathbb{B}$-module being a sum of copies of $\mathbb{C}^2$ and hence even-dimensional over $\mathbb{C}$; the vanishing of the symmetric invariant, $\{T_a,T_b\}=-\tfrac12\delta_{ab}e_t$ and hence $d_{abc}=0$ for the compact factor; and the non-associativity of the octonions, which removes the Jacobi identity on which the curvature and the Bianchi identity depend.

**Imported, and left visible.** The group $SU(3)$ and its adjoint octet; the Gell-Mann matrices, the tensors $f_{abc}$ and $d_{abc}$ and their values; the triplet of the quarks; the QCD action, the self-couplings and the beta function; asymptotic freedom and confinement; the enlarged-carrier embedding $SU(3)\subset \mathrm{U}(3)\subset \mathrm{U}(4)$ of $M_4(\mathbb{C})$; and the explicit closed forms of the embedded $\mathrm{SU}(3)$ elements in biquaternion parameters, which write $\mathcal{A}_{\imath}$ and the finite local transformations out but do not put them in $\mathbb{B}$. The algebra supplies the ceiling and the free kinematics; the triplet data are standard and external.

**Not supplied.** The strong group, the octet, the triplet, the symmetric invariant, the group factors, the running of the strong coupling and the confinement dynamics. The framework reaches the electroweak factor of the Standard Model symmetry group and not the group factor. As everywhere in the series, no empirical content is added.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

The gluon is the massless spin-one connection of $SU(3)$, eightfold degenerate in the adjoint representation, with the action
$$
S_{\mathrm{QCD}}=-\frac14\int d^4r\,\sum_a G_{\imath\jmath a}G_{\imath\jmath a},
\qquad
G_{\imath\jmath a}=\frac{\partial}{\partial R_{\imath}}G_{\jmath a}-\frac{\partial}{\partial R_{\jmath}}G_{\imath a}+g_s\sum_{b,c}f_{abc}G_{\imath b}G_{\jmath c} ,
$$
self-coupling through $f_{abc}$, asymptotically free with $b_0=11-\frac23N_f$, and confining at long distances. The framework reaches its **free kinematics**: a fixed gluon is a massless material vector with the self-dual/anti-self-dual helicity decomposition and the field-strength invariants of the companion articles, indistinguishable at the level of the free field from the photon.

The framework does not reach the **octet**, and the failure has an algebraic root:
$$
\dim_\mathbb{R}\mathbb{B}=8,
\qquad
\dim_\mathbb{R}\mathrm{U}(2)=4=\dim_\mathbb{R}\mathbb{B}_{\Phi},
\qquad
\dim_\mathbb{R}\mathrm{SU}(3)=8,
$$
so the compact part of the algebra is four-dimensional and cannot contain the eight-dimensional compact strong algebra. The module count reinforces the matter side: every $\mathbb{B}$-module is a sum of copies of $\mathbb{C}^2$ and has even complex dimension, whereas the triplet is three-dimensional; the octet's dimension eight is even, so this argument constrains the triplet and not the gluon. The invariant tensors are the third obstruction: the compact factor's symmetric invariant vanishes, $\{T_a,T_b\}=-\tfrac12\delta_{ab}e_t$ and $d_{abc}=0$, whereas $SU(3)$ has the nonzero symmetric tensor $d_{abc}$ with the components listed above, recomputed from the Gell-Mann matrices together with $f_{abc}$ and the Casimirs $C_2(\text{adj})=3$, $C_2(\text{fund})=\frac43$, $T(\text{fund})=\frac12$.

The one structure that carries the octet is the octonion algebra: $\dim_\mathbb{R}\mathbb{O}=8$, $\mathrm{Aut}(\mathbb{O})=G_2\supset SU(3)$, and $\mathbf{1}\oplus\mathbf{3}\oplus\bar{\mathbf{3}}$ under $SU(3)$. It is non-associative, so the commutator is not a Lie bracket, the Jacobi identity fails, and the curvature, Bianchi identity and BRST structure the framework uses all lapse. The octet is therefore not merely absent from the biquaternion algebra; it is present only in an algebra that lacks associativity, which is the property the framework's connection construction cannot do without. The enlarged carrier $M_2(\mathbb{B})\cong M_4(\mathbb{C})\supset \mathrm{U}(3)\supset SU(3)$ can host the group, at the price of making the index external, and the elements of the embedded $\mathrm{SU}(3)$ have explicit closed forms in biquaternion parameters, so the potential and the finite local transformations can be written out on the enlarged carrier even though they are not in $\mathbb{B}$. The gluon thus closes the subcategory as its ceiling: the framework's sector is $\mathrm{U}(1)\times SU(2)$, the electroweak factor, and the group factor is outside.

### The Chain Algebra: An Associative Octonionic Route

The argument just given is an argument about the octonions **used as the non-associative algebra of fields**, and on that interpretation it is decisive: the commutator of two octonions is not a Lie bracket, the Jacobiator measures the associator, and no connection theory of the usual kind can be built on the octonions themselves. It is not the whole story, because an octonionic route to $SU(3)$ need not use the octonions as the algebra of fields. The **left multiplications** of the complex octonions form an associative algebra, the complex octonionic chain algebra,
$$
\mathbb{C}\otimes_{\mathrm{chain}}\mathbb{O}\cong\mathrm{Cl}(6)\cong M_8(\mathbb{C}),
$$
of complex dimension $64$; in this algebra the commutator is a Lie bracket, the Jacobi identity holds, and the curvature, the Bianchi identity and the BRST structure are available exactly as in the framework's own construction. The chain algebra contains an intrinsic $SU(3)$ — the stabiliser of a maximal totally isotropic subspace, equivalently of the unit $e_7$ inside $\mathrm{Aut}(\mathbb{O})=G_2$ — and its minimal left ideal carries triplet multiplets with the charge spectrum $0,1/3,2/3,1$.

This does not contradict the ceiling, because it does not take place in $\mathbb{B}$: it enlarges the carrier to an associative Clifford algebra. What it corrects is the impression that the octonionic road to the strong group necessarily costs associativity. The non-associativity of the octonions is exactly what makes the chain algebra **larger** than the algebra itself, and the chain algebra is associative; the octonionic route therefore pays the price of a carrier outside $\mathbb{B}$, the same price the enlarged carrier of the previous paragraph pays, and not the price of a failed Jacobi identity. The construction is worked out in the companion literature, where the chain algebra, its intrinsic $\mathrm{SU}(3)$ and the minimal left ideal are computed.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}\cong M_2(\mathbb{C})$ | Biquaternion algebra; real dimension 8 |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_{\imath} \vec e_{\jmath}=-\delta_{\imath\jmath}e_t+\sum_{\imath}\varepsilon_{\imath\jmath k}\vec e_{\imath}$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{\Phi}=\mathrm{span}_\mathbb{R}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$ | Compact part of the algebra; real dimension 4 |
| $\mathrm{U}(2)=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$ | Maximal compact subalgebra; real dimension 4 |
| $\mathrm{SU}(2)=\mathrm{span}_\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\}$, $[e_a,e_b]=2\sum_c\varepsilon_{abc}e_c$ | Compact factor and its structure constants |
| $f_{abc}=2\varepsilon_{abc}$, $\{T_a,T_b\}=-\tfrac12\delta_{ab}e_t$ | Antisymmetric invariant of the compact factor, in the unnormalized basis $e_a$; vanishing symmetric invariant $d_{abc}=0$ |
| $\mathrm{SU}(3)$, $\dim_\mathbb{R}\mathrm{SU}(3)=8$ | The strong algebra; not reachable from the compact part |
| $G_{\imath a}$ $(a=1,\dots,8)$ | Gluon fields; adjoint octet |
| $G_{\imath\jmath a}=\frac{\partial}{\partial R_{\imath}}G_{\jmath a}-\frac{\partial}{\partial R_{\jmath}}G_{\imath a}+g_s\sum_{b,c}f_{abc}G_{\imath b}G_{\jmath c}$ | Gluon field strength; a triplet component, no tilde |
| $[\digamma_{\mathrm{gmn},a},\digamma_{\mathrm{gmn},b}]=2i\sum_c f_{abc}\digamma_{\mathrm{gmn},c}$, $\{\digamma_{\mathrm{gmn},a},\digamma_{\mathrm{gmn},b}\}=\tfrac43\delta_{ab}I+2\sum_c d_{abc}\digamma_{\mathrm{gmn},c}$ | Gell-Mann tensors |
| $f_{123}=1$, $f_{147}=\tfrac12$, $f_{156}=-\tfrac12$, $f_{458}=\tfrac{\sqrt3}{2}$ | Sample nonzero $SU(3)$ components of the invariant $f_{abc}$ (verified) |
| $d_{118}=\tfrac1{\sqrt3}$, $d_{146}=\tfrac12$, $d_{448}=-\tfrac{1}{2\sqrt3}$, $d_{888}=-\tfrac1{\sqrt3}$ | Sample nonzero $SU(3)$ components of the invariant $d_{abc}$ (verified) |
| $C_2(\mathrm{adj})=3$, $C_2(\mathrm{fund})=\tfrac43$, $T(\mathrm{fund})=\tfrac12$ | $SU(3)$ Casimir data (verified) |
| $\beta_{g_s}=-\tfrac{g_s^3}{16\pi^2}b_0$, $b_0=11-\tfrac23N_f$ | One-loop QCD coefficient |
| $\mathbb{B}\otimes\Lambda$ | Grassmann envelope adjacent to the algebra |
| $\mathbb{O}$, $\mathrm{Aut}(\mathbb{O})=G_2\supset SU(3)$ | Octonions; the non-associative carrier of $SU(3)$ |
| $M_2(\mathbb{B})\cong M_4(\mathbb{C})\supset \mathrm{U}(4)\supset \mathrm{U}(3)\supset SU(3)$ | Enlarged carrier; index external |
| $\mathcal{A}_{\imath}=g_s\sum_a G_{\imath a}\digamma_{\mathrm{gmn},a}/2$ | Potential in the embedded $\mathfrak{su}(3)$; a $3\times3$ traceless anti-Hermitian block of the enlarged carrier |
| $\mathrm{U}(1)\times SU(2)$ | The framework's sector; the electroweak factor |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The metric, the identity matrix; with $Q_t=i q'_t$ the material interval is $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$ |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Plain trace reading, distinct from the matrix trace |
| $a,b,c$; ${\imath},\jmath$ | Internal triplet and spacetime indices, written low; every contraction is an explicit sum |

## Further Reading

- M. Gell-Mann, "A schematic model of baryons and mesons," *Physics Letters* **8** (1964) 214–215, for the threefold degree of freedom and the quark model.
- H. Fritzsch, M. Gell-Mann and H. Leutwyler, "Advantages of the color octet gluon picture," *Physics Letters B* **47** (1973) 365–368, for the octet of connection and the non-abelian action.
- D. J. Gross and F. Wilczek, "Ultraviolet behavior of non-abelian gauge theories," *Physical Review Letters* **30** (1973) 1343–1346, for asymptotic freedom.
- H. D. Politzer, "Reliable perturbative results for strong interactions?," *Physical Review Letters* **30** (1973) 1346–1348, for the one-loop beta function and its sign.
- S. Weinberg, *The Quantum Theory of Fields, Vol. II: Modern Applications* (Cambridge, 1996), for the Yang–Mills theory, the structure constants and the Casimir data.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the QCD Lagrangian, the self-couplings and the beta function.
- W. G. McKay and J. Patera, *Tables of Dimensions, Indices, and Branching Rules for Representations of Simple Lie Algebras* (Dekker, 1981), for the $SU(3)$ invariant tensors and their normalization.
- J. F. Cornwell, *Group Theory in Physics, Vol. II* (Academic Press, 1984), for the symmetric and antisymmetric invariant tensors of $SU(3)$ and the absence of a symmetric invariant for $SU(2)$.
- M. Günaydin and F. Gürsey, "Quark structure and octonions," *Journal of Mathematical Physics* **14** (1973) 1651–1667, for the octonion realization of $SU(3)$ and the $G_2$ automorphism group.
- R. D. Schafer, *An Introduction to Nonassociative Algebras* (Academic Press, 1966), for the failure of associativity and of the Jacobi identity in the octonions.
- J. C. Baez, "The octonions," *Bulletin of the American Mathematical Society* **39** (2002) 145–205, for the normed division algebras, $\mathrm{Aut}(\mathbb{O})=G_2$, and the $SU(3)$ structure of the imaginary octonions.
- K. G. Wilson, "Confinement of quarks," *Physical Review D* **10** (1974) 2445–2459, for the lattice formulation in which the confining area law is established.
- G. 't Hooft, "A planar diagram theory for strong interactions," *Nuclear Physics B* **72** (1974) 461–473, for the large-$N$ structure of the strong group.
- A. Gsponer, "Explicit closed-form parametrization of SU(3) and SU(4) in terms of complex quaternions and elementary functions," arXiv:math-ph/0211056v2, 2002, for the explicit closed forms of the embedded $\mathrm{SU}(3)$ elements in biquaternion parameters used in *The Enlarged Carrier and the Price of Embedding*.
