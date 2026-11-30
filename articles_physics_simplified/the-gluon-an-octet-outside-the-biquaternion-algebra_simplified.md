# __The Gluon: An Octet Outside the Biquaternion Algebra (simplified)__

----> <a href="../articles_physics/the-gluon-an-octet-outside-the-biquaternion-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The gluon is the connection the framework cannot host: the octet spans an eight-dimensional compact algebra while the algebra's compact part is four-dimensional, so what the framework reaches is a single gluon's free kinematics and not the triplet multiplet.

The obstruction is not the number eight — $\mathbb{B}\cong M_2(\mathbb{C})$ is eight-dimensional over the reals — but that the *compact* Lie structure inside the algebra is four-dimensional:

$$
\mathrm{U}(2)=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2),\qquad \dim_{\mathbb{R}}\mathrm{U}(2)=4,
\qquad\text{versus}\qquad
\mathrm{SU}(3),\qquad \dim_{\mathbb{R}}\mathrm{SU}(3)=8,
$$

and no eight-dimensional compact subalgebra is to be found. The algebra reaches $SU(2)\times\mathrm{U}(1)$, which is the electroweak factor of the Standard Model's $SU(3)\times SU(2)\times\mathrm{U}(1)$; the group factor $SU(3)$ is not reached, and the octet is its marker.

The octet is inside the carrier's group and still outside the algebra: the strong group sits in $\mathfrak{su}(4)$ as $\mathbf{8}_0\subset\mathbf{15}$, which is $8=15-1-6$ — the gluons sharing the adjoint with the $B$–$L$ boson and the six leptoquarks — yet $\mathfrak{su}(4)\cap\operatorname{Comm}L(\mathbb{H})=\mathfrak{su}(2)$, so the larger group turns the octet into the residual of a group rather than removing the obstruction. The tier is T3. "Outside the algebra" is a Layer-A sentence and stays true: not an element of $\mathbb{B}$, not $\mathbb{B}$-linear; the frame's claim is that the octet has an address — $\mathrm{SU}(3)$ acting on a formal copy of the four-dimensional carrier as $\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb{C}e_t)$, each of its eight generators a sum of two or three Conway words $e_{\imath}[\,]e_{\jmath}$, none a single product.

## The Load-Bearing Ideas

### 1. The gluon in standard QCD, and the three facts to hold against the algebra

QCD is the connection theory of $SU(3)$ with coupling $g_s$, whose connections are eight massless vectors $G_{\imath a}$, $a=1,\dots,8$, one per generator $\digamma_{\mathrm{gmn},a}/2$:

$$
S_{\mathrm{QCD}}=-\frac14\int d^4r\sum_a G_{\imath\jmath a}G_{\imath\jmath a},\qquad
G_{\imath\jmath a}=\frac{\partial G_{\jmath a}}{\partial R_{\imath}}-\frac{\partial G_{\imath a}}{\partial R_{\jmath}}+g_s\sum_{b,c}f_{abc}G_{\imath b}G_{\jmath c},
$$

with structure constants defined by

$$
[\digamma_{\mathrm{gmn},a},\digamma_{\mathrm{gmn},b}]=2i\sum_c f_{abc}\digamma_{\mathrm{gmn},c},\qquad
\{\digamma_{\mathrm{gmn},a},\digamma_{\mathrm{gmn},b}\}=\frac43\delta_{ab}I+2\sum_c d_{abc}\digamma_{\mathrm{gmn},c},
$$

$\digamma_{\mathrm{gmn},a}$ the Gell-Mann matrices normalised by $\operatorname{Tr}(\digamma_{\mathrm{gmn},a}\digamma_{\mathrm{gmn},b})=2\delta_{ab}$, the first tensor totally antisymmetric and the second totally symmetric. The independent nonzero components were recomputed directly from the Gell-Mann matrices, the signs reproduced exactly, the imaginary parts zero to machine precision:

$$
f_{123}=1,\quad f_{147}=f_{246}=f_{257}=f_{345}=\tfrac12,\quad f_{156}=f_{367}=-\tfrac12,\quad f_{458}=f_{678}=\tfrac{\sqrt3}{2},
$$

$$
d_{118}=d_{228}=d_{338}=\tfrac{1}{\sqrt3},\quad d_{146}=d_{157}=d_{256}=d_{344}=d_{355}=\tfrac12,\quad d_{247}=d_{366}=d_{377}=-\tfrac12,
$$

$$
d_{448}=d_{558}=d_{668}=d_{778}=-\tfrac{1}{2\sqrt3},\qquad d_{888}=-\tfrac{1}{\sqrt3}.
$$

The one-loop running is

$$
\beta_{g_s}=-\frac{g_s^3}{16\pi^2}b_0,\qquad b_0=\frac{11}{3}C_2(G)-\frac23\sum_{\text{Weyl}}T(r)=11-\frac23N_f,
$$

the last form for $N_f$ Dirac quark flavours, positive — $b_0=11$ in the pure theory and $b_0=7$ for six flavours — so the coupling decreases at short distances (asymptotic freedom) and grows at long distances, where the theory confines, with non-singlet states absent and the potential between static triplet sources growing linearly, the area law of the Wilson loop with a string tension.

Three facts about the octet are the ones to hold against the algebra: its dimension is eight, $\dim\mathrm{SU}(3)=8$; its group's defining representation is the three-dimensional triplet of the quarks; and its invariant tensors include both the antisymmetric $f_{abc}$ and the symmetric $d_{abc}$, the latter genuinely $SU(3)$ — for $SU(2)$ the corresponding symmetric invariant vanishes identically. So the octet presupposes a three-dimensional module and an eight-dimensional compact algebra.

### 2. What the framework reaches: the free constituent

Fix the index $a$: the component $G_{\imath a}$ is a massless, electrically neutral, spin-one field whose free equation is the Maxwell equation of the companion articles. The octet's potential and field strengths are Lie-algebra-valued, not single elements of $\mathbb{B}$, and carry no tilde; they are expanded into components $G_{\imath a}$ and $G_{\imath\jmath a}$ with the index kept explicit.

Two qualifications keep the statement exact: this is the free kinematics, not the triplet multiplet — one massless vector field with a fixed external label, the label not assigned by the algebra and the eightfold multiplicity and $\mathrm{SU}(3)$ symmetry not produced; and the spin-one carrier is a connection, not a matter module — the algebra's matter modules do not exceed spin one-half, so carrying spin one does not help with the multiplet, which is a property of the symmetry group and not of the free field.

### 3. The four obstructions

The dimension of the compact algebra. The anti-Hermitian part of $\mathbb{B}$ is the material sector of real dimension four,

$$
\mathbb{B}_\Phi=\mathrm{span}_{\mathbb{R}}\{ie_t,\vec e_x,\vec e_y,\vec e_z\},\qquad \dim_{\mathbb{R}}\mathbb{B}_\Phi=4,
$$

which is the maximal compact subalgebra of $\mathbb{B}$, the compact real form of $\mathrm{GL}(2,\mathbb{C})$ with Cartan decomposition $\mathrm{GL}(2,\mathbb{C})=\mathrm{U}(2)\oplus i\,\mathrm{U}(2)$, both factors of dimension four. A compact Lie algebra of dimension eight cannot embed in one of dimension four. Why "eight equals eight, so try to embed" fails even before the modules are examined: an algebra is realised as a subalgebra under the commutator, so an eight-dimensional one would be all of $\mathbb{B}$; but $\mathbb{B}\cong\mathrm{GL}(2,\mathbb{C})$ is not compact, its maximal compact subalgebra being the four-dimensional $\mathrm{U}(2)$, and an algebra must be compact, because a non-compact direction generates negative-norm states. The number eight that suggests an embedding is the real dimension of $\mathbb{B}$, not of its compact part — the compact part is half the algebra, and the half is $\mathrm{U}(2)$.

The dimension of the modules. A module over $M_2(\mathbb{C})$ is a complex vector space acted on linearly, the simple module is $\mathbb{C}^2$, and every module is a sum of copies, so every $\mathbb{B}$-module has even complex dimension; the triplet is three-dimensional over $\mathbb{C}$ and so cannot be an intrinsic $\mathbb{B}$-module. The octet itself has complex dimension eight, which is even, so this obstruction does *not* exclude the adjoint by itself: the gluon's failure is not an odd-dimensional representation but that the group whose adjoint it is cannot be realised — the module obstruction and the group obstruction are different, and only the first is a counting argument on the representation.

The symmetric invariant. The framework's products supply the antisymmetric structure constants and only those: $f_{abc}=2\varepsilon_{abc}$ in the unnormalised basis $e_a$, equivalently $f_{abc}=\varepsilon_{abc}$ in the normalised basis $T_a=\tfrac12e_a$, and $[T_a,T_b]=2i\sum_c\varepsilon_{abc}T_c$ for the Hermitian generators $T_a=ie_a\in\mathbb{B}_\Psi$. There is no symmetric object, since

$$
\{T_a,T_b\}=\tfrac14(e_ae_b+e_be_a)=-\tfrac12\delta_{ab}e_t=2\operatorname{Sc}(T_aT_b)\,e_t,
$$

verified in the defining representation: the anticommutator is central, proportional to the trace rather than to a generator, and the traceless symmetric invariant vanishes, $d_{abc}=0$. $SU(3)$ by contrast has a nonzero totally symmetric $d_{abc}$. A framework whose invariant tensors are exhausted by the antisymmetric $\varepsilon$ supplies the three-gluon and four-gluon vertices in form — they are built from $f$ alone — but not the full invariant tensor algebra of the strong group; the symmetric tensor would have to be imported along with the group.

The octonion route and the price of non-associativity. The one structure that is eight-dimensional, carries $SU(3)$ and lies next to the quaternions is the octonions $\mathbb{O}$, with

$$
\operatorname{Aut}(\mathbb{O})=G_2,\qquad \dim G_2=14,\qquad G_2\supset SU(3),\qquad \dim SU(3)=8,
$$

the imaginary octonions decomposing as $\mathbb{R}\oplus\mathbb{C}^3$ over the reals — seven real dimensions, complexifying to $\mathbf{1}\oplus\mathbf{3}\oplus\bar{\mathbf{3}}$ — with $SU(3)$ the subgroup of $G_2$ fixing one imaginary unit and the multiplication encoded in the Fano plane. The price is associativity: $(xy)z\neq x(yz)$ in general, and the commutator is no longer a Lie bracket, the Jacobi identity failing,

$$
[[x,y],z]+[[y,z],x]+[[z,x],y]\neq0\quad\text{in general},
$$

the two failures being one, since the Jacobiator is six times the associator,

$$
[[x,y],z]+[[y,z],x]+[[z,x],y]=6\bigl((xy)z-x(yz)\bigr),
$$

an identity verified in the standard realisation of $\mathbb{O}$. The framework's entire connection construction rests on that identity: the curvature is the commutator of covariant derivatives, $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$; the Bianchi identity is the Jacobi identity of the covariant derivatives; and the closure of the algebra and the consistency of the Faddeev–Popov and BRST constructions use it.

### 4. The enlarged carrier and the price of embedding

The octet can always be embedded if the carrier is enlarged:

$$
M_2(\mathbb{B})\cong\mathsf{M}_2(M_2(\mathbb{C}))\cong M_4(\mathbb{C}),
$$

whose $*$-unitary group of $\mathbb{C}^4$ contains $\mathrm{U}(3)$ and hence $SU(3)$ as a block-diagonal subgroup,

$$
SU(3)\subset\mathrm{U}(3)\subset\mathrm{U}(4),\qquad \dim_{\mathbb{R}}SU(4)=15,
$$

with the triplet realised in a three-dimensional subspace of the four-dimensional defining space. The price is visible in the statement: the index is then *external*, adjoined to the algebra as the extra dimension of $\mathbb{C}^4$, and the symmetry group is a subgroup of the group of invertibles of the enlarged matrix algebra, not a structure of $\mathbb{B}$ — the triplet is not a module over $\mathbb{B}$ but over $M_4(\mathbb{C})$, which happens to be three-dimensional.

Where the gluon then lives: the potential is the $\mathfrak{su}(3)$-valued one-form

$$
\mathcal{A}_{\imath}=g_s\sum_a G_{\imath a}\frac{\digamma_{\mathrm{gmn},a}}{2},
$$

a traceless anti-Hermitian $3\times3$ complex matrix, an element of $\mathfrak{su}(3)\subset\mathfrak{u}(3)\subset\mathfrak{u}(4)$; it is not an element of the algebra and not a linear function of one, while it *is* an element of the endomorphism algebra of the enlarged carrier as a $3\times3$ block with the fourth direction inert. That is the exact sense in which the octet is outside $\mathbb{B}$.

### 5. The boundary of the category

Three statements summarise the boundary and must not be conflated: the free gluon is reached — a fixed gluon is a massless spin-one material vector whose free equation, helicity decomposition, invariants and quantisation are the framework's, as for the photon; the triplet multiplet is not reached — the octet presupposes $SU(3)$, whose compact algebra is eight-dimensional against the algebra's four, and whose triplet is three-dimensional against every $\mathbb{B}$-module being even-dimensional; and the self-couplings are reached in form, not in triplet data — the three- and four-gluon vertices have the same Lie-algebraic structure as the framework's $SU(2)$ self-couplings with $f_{abc}$ in place of $2\varepsilon_{abc}$, the framework supplying the form and importing the $SU(3)$ tensors.

So the algebra carries the electroweak factor exactly, carries a single gluon's free kinematics, and does not carry the octet or its triplet.

## Five-Sentence Summary

1. QCD's gluon is the $\mathfrak{su}(3)$-valued connection with eight components, self-couplings built from $f_{abc}$ and $d_{abc}$, $b_0=11-\tfrac23N_f$ (positive, $11$ pure and $7$ at six flavours) and confinement.
2. The framework reaches a fixed gluon completely: a massless, neutral, spin-one material vector satisfying the Maxwell equation, with the index kept as external data.
3. The octet fails on four counts: the compact algebra is four-dimensional against eight; the module obstruction rules out the triplet (though not the even-dimensional octet); the symmetric invariant $d_{abc}$ vanishes identically since $\{T_a,T_b\}$ is central; and the octonion route pays with non-associativity, whose Jacobiator is six times the associator and which the whole connection construction needs.
4. The octet can be embedded in $M_4(\mathbb{C})\cong M_2(\mathbb{B})$ with $SU(3)\subset\mathrm{U}(3)\subset\mathrm{U}(4)$, $\dim_{\mathbb{R}}SU(4)=15$, at the price of the index becoming external.
5. Hence the boundary: free kinematics reached, multiplet not reached, self-couplings reached in form only.

## One-Sentence Version

The gluon's free kinematics is wholly the framework's, but its octet is not, because the algebra's compact part is four-dimensional $\mathrm{U}(2)$ and its modules even-dimensional, leaving $SU(3)$ as an address on an enlarged carrier rather than a structure of the algebra.

## What This Simplification Omits

- The summary, the notation table and further reading; the conventions paragraph restating the companion articles; the extended chain-algebra octonionic aside; the closed forms of embedded $SU(3)$ elements in biquaternion parameters; the informational interpretation and lattice references; and the supplied/imported/not-supplied ledger in full.

Kept: the claim with $\dim\mathrm{U}(2)=4$ against $\dim\mathrm{SU}(3)=8$ and the electroweak factor; the $\mathbf{8}_0\subset\mathbf{15}$ restatement with $8=15-1-6$ and $\mathfrak{su}(4)\cap\operatorname{Comm}L(\mathbb{H})=\mathfrak{su}(2)$; the tier T3 and the Layer-A/Layer-B reading with $\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb{C}e_t)$ and the Conway words; the QCD action and field strength with $g_s$ and $f_{abc}$; both Gell-Mann displays with the normalisation; every listed $f$ and $d$ component; the recomputation check with machine-precision imaginary parts; the beta function with $b_0=11$ and $b_0=7$ at six flavours; asymptotic freedom and the area law; the three octet facts and the vanishing $SU(2)$ symmetric invariant; the free-constituent statement and both qualifications; $\mathbb{B}_\Phi$ and the Cartan decomposition; the compactness and negative-norm argument; the module argument including the even-dimension escape for the octet; the structure constants $f_{abc}=2\varepsilon_{abc}$ in both bases; the anticommutator display and $d_{abc}=0$; the octonion data with $G_2$, $\dim14$, $\mathbb{R}\oplus\mathbb{C}^3$, the Fano plane; the non-associativity and Jacobiator display; the connection-construction dependence on the Jacobi identity; the embedding display with $SU(3)\subset\mathrm{U}(3)\subset\mathrm{U}(4)$ and $\dim_{\mathbb{R}}SU(4)=15$; the $\mathcal{A}_{\imath}$ display and the external-index price; and the three boundary statements.
