# __Product and Form Conventions (simplified)__

----> <a href="../articles_physics/product-and-form-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The complex biquaternion space carries exactly twelve products — four general products, one for each choice of reading the two slots as they stand or through ${}^{\natural}$ and ${}^{*}$, each split into a symmetric part (the full dot $\bullet$) and an antisymmetric part (the wedge $\wedge$) — and exactly four forms, one for each pair of conjugations applied to the two arguments, the two lists being one list read twice, tied by a single sign rule that lets the series say which form is the metric and which is the inner product without having to choose.

These are conventions only: the properties and namesake theorems belong to the companion articles on the four forms and the four algebraic norms, and the physical interpretations to the articles that own them. No contravariant index appears here or anywhere in the series; the one metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, which being the identity raises nothing, so every coefficient is written low and every contraction as a sum with the weight $\sum_{\imath}\varepsilon_{\imath}$ (the slot signs).

## The Load-Bearing Ideas

### 1. Four slots combinations, twelve names

Write the elements $\tilde Q_1=Q_{1t}e_t+\vec Q_1$ and $\tilde Q_2=Q_{2t}e_t+\vec Q_2$, with $\vec Q_1=(Q_{1x},Q_{1y},Q_{1z})$ and similarly $\vec Q_2$, $(\vec Q_1,\vec Q_2)$ the Euclidean inner product, $\vec Q_1\times\vec Q_2$ the cross product in the units $\vec e_x,\vec e_y,\vec e_z$, and $\overline{\vec Q_2}$ the coefficientwise conjugate. Every product is a scalar part (a multiple of $e_t$) plus a vector part.

The first slot is read as it stands or through the intrinsic ${}^{\natural}$ (plain against quaternionic families); the second as it stands or through ${}^{*}$ (bilinear against sesquilinear families). The four general products are

$$
\tilde Q_1\tilde Q_2=\bigl[Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)\bigr]+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2,
$$

$$
\tilde Q_1\tilde Q_2^{*}=\bigl[Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2})\bigr]-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1-\vec Q_1\times\overline{\vec Q_2},
$$

$$
\tilde Q_1^{\natural}\tilde Q_2=\bigl[Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)\bigr]+Q_{1t}\vec Q_2-Q_{2t}\vec Q_1-\vec Q_1\times\vec Q_2,
$$

$$
\tilde Q_1^{\natural}\tilde Q_2^{*}=\bigl[Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2})\bigr]-Q_{1t}\overline{\vec Q_2}-\overline{Q_{2t}}\vec Q_1+\vec Q_1\times\overline{\vec Q_2}.
$$

Only the first is associative; $e_t$ is invertible on both sides for it, right only for $\tilde Q_1\tilde Q_2^{*}$, left only for $\tilde Q_1^{\natural}\tilde Q_2$, and on neither side for the double-conjugated product. Each splits into a half-sum and a half-difference under the exchange that keeps the class of the product — the interchange for the two bilinear families, the conjugate transpose for the two sesquilinear ones — giving eight further names: the Jordan product $\tilde Q_1\bullet\tilde Q_2$, the Hermitian form $\tilde Q_1\bullet_{*}\tilde Q_2=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ (central-valued, this is the symmetric plain sesquilinear product), the quaternion form $\tilde Q_1\bullet_{\natural}\tilde Q_2$, the symmetric quaternionic sesquilinear product, and the four wedges, all of which have zero scalar part and lie in the vector subspace. The subscripts name the slots exactly as for the forms: none, ${}_{\natural}$, ${}_{*}$, ${}_{\natural*}$. The reconstruction is one identity per slot:

$$
\tilde Q_1\tilde Q_2=\tilde Q_1\bullet\tilde Q_2+\tilde Q_1\wedge\tilde Q_2,\quad \tilde Q_1\tilde Q_2^{*}=\tilde Q_1\bullet_{*}\tilde Q_2+\tilde Q_1\wedge_{*}\tilde Q_2,\quad \tilde Q_1^{\natural}\tilde Q_2=\tilde Q_1\bullet_{\natural}\tilde Q_2+\tilde Q_1\wedge_{\natural}\tilde Q_2,\quad \tilde Q_1^{\natural}\tilde Q_2^{*}=\tilde Q_1\bullet_{\natural*}\tilde Q_2+\tilde Q_1\wedge_{\natural*}\tilde Q_2,
$$

so the eight parts carry the whole content of the twelve, and in particular $\tilde Q_1\wedge\tilde Q_2=\vec Q_1\times\vec Q_2$ and $\tilde Q_1\wedge_{\natural*}\tilde Q_2=\vec Q_1\times\overline{\vec Q_2}$.

### 2. The two antisymmetrisations are not one operation

The eight parts come from the class-preserving exchange. The bare interchange of the two arguments gives a *second* antisymmetrisation and different objects — the symmetrised sesquilinear product and the sesquilinear commutator

$$
[\tilde Q_1,\tilde Q_2]_\varsigma=\tilde Q_1\tilde Q_2^{*}-\tilde Q_2\tilde Q_1^{*},
$$

whose values lie in the anti-Hermitian part. The full dot $\bullet$ and the wedge $\wedge$ are reserved for the class-preserving exchange, so neither names these; the two operations are not the same, and the current of a scalar field is the commutator, $\tilde J_{\Phi}=i[\tilde{Ξ}^{*}(\tilde\nabla_\Phi\tilde{Ξ})-(\tilde\nabla_\Phi\tilde{Ξ}^{*})\tilde{Ξ}]$ (with $\tilde{Ξ}$ the complex field and $\tilde\nabla_\Phi$ the biquaternionic gradient).

The construction is not special to $\mathbb{B}$. On the commutative reduced biquaternions $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}$ (the tessarines, equivalently the double-complex numbers), four of the twelve coincide, $\tilde Q_1\bullet\tilde Q_2=\tilde Q_1\tilde Q_2$ and $\tilde Q_1\bullet_{\natural*}\tilde Q_2=\tilde Q_1^{\natural}\tilde Q_2^{*}$ while $\tilde Q_1\wedge\tilde Q_2=0$ and $\tilde Q_1\wedge_{\natural*}\tilde Q_2=0$, leaving eight distinct algebraic structures.

### 3. Four maps, four forms

The tensor product of two rings that each carry the identity and the conjugation carries $2\times2=4$ maps: the identity (an automorphism, $\mathbb{C}$-linear), the bar (an automorphism, antilinear, acting on the scalars only), ${}^{\natural}$ (an anti-automorphism, $\mathbb{C}$-linear, touching only the quaternion factor) and ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ (an anti-automorphism, antilinear). The ${}^{\flat}=-{}^{*}$ is a derived sign, not a fifth map: it reverses with a twist, $(\tilde Q_1\tilde Q_2)^{\flat}=-\tilde Q_2^{\flat}\tilde Q_1^{\flat}$, so it is an involution of the underlying real space only, its fixed space the material sector; a text that counts it as a fifth map will misread the lattice. The series writes a generic $\mathrm{Form}(\tilde Q_1,\tilde Q_2)$ whose four instances these are:

| Form | Maps applied | Value | On $\mathbb{B}_{\Phi}$ | Inertia |
|---|---|---|---|---|
| Plain | identity, identity | $\mathrm{Sc}(\tilde Q_1\tilde Q_2)=Q_{1t}Q_{2t}-Q_{1x}Q_{2x}-Q_{1y}Q_{2y}-Q_{1z}Q_{2z}$ | $-{r'_{t}}^{2}-x^{2}-y^{2}-z^{2}$ | $(0,4)$ |
| Quaternionic | ${}^{\natural}$, identity | $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=Q_{1t}Q_{2t}+Q_{1x}Q_{2x}+Q_{1y}Q_{2y}+Q_{1z}Q_{2z}$ | $-{r'_{t}}^{2}+x^{2}+y^{2}+z^{2}$ | $(3,1)$ |
| Hermitian | identity, ${}^{*}$ | $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=Q_{1t}\bar Q_{2t}+Q_{1x}\bar Q_{2x}+Q_{1y}\bar Q_{2y}+Q_{1z}\bar Q_{2z}$ | ${r'_{t}}^{2}+x^{2}+y^{2}+z^{2}$ | $(4,0)$ |
| Krein | ${}^{\natural}$, ${}^{*}$ | $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})=Q_{1t}\bar Q_{2t}-Q_{1x}\bar Q_{2x}-Q_{1y}\bar Q_{2y}-Q_{1z}\bar Q_{2z}$ | ${r'_{t}}^{2}-x^{2}-y^{2}-z^{2}$ | $(1,3)$ |

The two bilinear forms are $\mathbb{C}$-bilinear in both slots; the two sesquilinear forms are linear in the first and antilinear in the second. Each form is the scalar part of its own product, and each is the trace of that product in the $2\times2$ image up to the factor $2$, $2\langle\tilde Q_1,\tilde Q_2\rangle_{*}=2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$, where $2$ is the dimension of that image and not a property of the form. An inertia is written $(n,m)$ with the positive directions counted first, so a form with four negative directions is $(0,4)$.

Where a mark degenerates, the brackets collapse two-and-two rather than becoming a different convention: on $\mathbb{C}$ the quaternionic bracket is the plain one and the Krein bracket the Hermitian one; on $\mathbb{H}$ the Hermitian form is the quaternionic one and the Krein the plain; on the reduced biquaternions, where no mark degenerates, all four stay distinct. In $\mathbb{C}$ the star bracket is definite *and* multiplicative at once, with modulus $\sqrt{\langle Q\rangle_{*}}$; in the split-complex numbers $\mathbb{C}_{\mathrm{spl}}$ (with $j^{2}=+1$) the two brackets exchange inertias, definite and multiplicative being split across them, since $(1+j)(1-j)=0$ with $1\pm j\neq0$; over the dual numbers both brackets realify to $q^{2}$ and the topology is the Euclidean form $q^{2}+q'^{2}$ of the coefficient plane, which is not one of the brackets.

### 4. The Hermitian form carries probability

The Hermitian norm is the only one of the four that is positive definite on the whole algebra; the plain form is definite only on a sector, with opposite signs on the two. The normalisation is $\langle e_t,e_t\rangle_{*}=1$, a normalised state has $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$, and the Born weight is a ratio of pairings, $p=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi})/2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})\in[0,1]$ for a state $\tilde{Ϛ}_{\Psi}\ge0$ and an effect $0\le\tilde H_{\Psi}\le e_t$ — manifestly non-negative because the form is positive definite on the whole algebra. The unstarred trace is real, since $(AB)^{\dagger}=BA$ for Hermitian $A,B$ gives $\overline{\mathrm{tr}(AB)}=\mathrm{tr}(AB)$, and non-negative here because $\mathrm{tr}(AB)=\mathrm{tr}(A^{1/2}BA^{1/2})\ge0$.

The scalar part is a reading of the form against the unit, $\mathrm{Sc}(\tilde Q)=\langle\tilde Q,e_t\rangle_{*}$, and the read order is fixed once for the series: form with star, scalar with star, plain scalar on $\mathbb{B}_{\Psi}$, trace at normalisation last. The Hermitian norm is not the normalising functional: on a state it reads $\langle\tilde{Ϛ}_{\Psi}\rangle_{*}=\tfrac14(1+\lvert\vec s_{\Psi}\rvert^{2})$, varying from $\tfrac14$ to $\tfrac12$ across the Bloch ball ($\vec s_{\Psi}$ the Bloch vector).

The type is decided by the second argument, because the scalars are central and $\mathrm{Sc}$ is $\mathbb{C}$-linear: a $\mathbb{C}$-linear conjugation passes a complex scalar out unchanged, an antilinear one conjugates it. Hence $\langle\tilde Q_1,\digamma_{\mathrm{scl}}\tilde Q_2\rangle=\digamma_{\mathrm{scl}}\langle\cdot\rangle$ and $\langle\tilde Q_1,\digamma_{\mathrm{scl}}\tilde Q_2\rangle_{\natural}=\digamma_{\mathrm{scl}}\langle\cdot\rangle_{\natural}$, but $\langle\tilde Q_1,\digamma_{\mathrm{scl}}\tilde Q_2\rangle_{*}=\bar\digamma_{\mathrm{scl}}\langle\cdot\rangle_{*}$ and the same with the bar for the Krein form; in the first argument no scalar is ever conjugated, every first-slot conjugation being $\mathbb{C}$-linear.

### 5. What is forced and what is chosen

The bilinear forms being $\mathbb{C}$-bilinear in both slots and the sesquilinear forms linear in the first and sesquilinear in the second is not a choice but a consequence of the $\mathbb{C}$-linearity of the quaternion sign together with the centrality of $\mathbb{C}$ in $\mathbb{B}$. Multiplication by $i$ reverses the sign of the two bilinear forms and leaves the two sesquilinear forms unchanged, since centrality puts either a factor $i^{2}=-1$ on both slots or on neither. What *is* chosen is the naming, the read order, and the convention that an inertia counts positive directions first — and a reader must not turn a choice into a theorem.

## Five-Sentence Summary

1. Two slots, each read plain or through its conjugation, give four general products, and the class-preserving exchange gives each a symmetric part written with $\bullet$ and an antisymmetric part written with $\wedge$, making twelve products written by their slots and subscripts.
2. The general product is the sum of its two parts, but the bare interchange of arguments is a different antisymmetrisation: the sesquilinear commutator $[\tilde Q_1,\tilde Q_2]_\varsigma$ lives in the anti-Hermitian part and is the current's object, while $\bullet$ and $\wedge$ never name it.
3. The four maps — identity, bar, ${}^{\natural}$ and ${}^{*}$, with $\flat=-{}^{*}$ a sign rather than a fifth map — applied to the two arguments give the plain, quaternionic, Hermitian and Krein forms, of inertias $(0,4)$, $(3,1)$, $(4,0)$ and $(1,3)$ on the material sector.
4. The Hermitian form is the only one positive definite on the whole algebra, it carries probability with $\langle e_t,e_t\rangle_{*}=1$ and normalised state pairing $\tfrac12$, and the factor $2$ in its trace reading is the dimension of the $2\times2$ image.
5. The bilinear/sesquilinear split and the sign behaviour under multiplication by $i$ are forced by the algebra, while the naming, the read order and the inertia convention are chosen.

## One-Sentence Version

The twelve products are four slot-and-conjugation choices each split into a $\bullet$ half-sum and a $\wedge$ half-difference, the four forms are the four maps read on two arguments with inertias $(0,4)$, $(3,1)$, $(4,0)$, $(1,3)$, and only the Hermitian one is positive definite on the whole algebra and therefore the one that carries probability.

## What This Simplification Omits

- The per-layer tables for $\mathbb{C}$, the split-complex numbers, the dual numbers, the reduced biquaternions, $\mathbb{H}$, the split-quaternions and the remaining layers, with their norms, inertias and roles.
- The detailed derivation of the symmetric and antisymmetric parts term by term, the Gram matrices and isometry groups, and the Summary of Notation.

Kept: the four general products in full, the reconstruction identities, the antisymmetrisation distinction with the commutator and the current, the reduced-biquaternion collapse to eight structures, the four forms with their inertia convention, the probability readings ($\langle e_t,e_t\rangle_{*}=1$, $\tfrac12$, $p\in[0,1]$, $\tfrac14$ to $\tfrac12$), and the forced-versus-chosen separation.
